"""
research_manager.py

Orchestrates the end-to-end research pipeline:
1) Plan searches (planner_agent)
2) Perform searches concurrently (search_agent)
3) Write report (writer_agent)
4) Email report (email_agent)

NOTES:
- Uses concurrency limits (Semaphore) to avoid rate limits.
- Uses timeouts and retries for robustness.
- Returns structured results instead of raw strings.
- Streams progress updates via async generator to support Gradio streaming.
"""

from __future__ import annotations

import asyncio
import time
from dataclasses import dataclass
from typing import Any, AsyncGenerator, Callable, Optional

from agents import Runner, trace, gen_trace_id
from planner_agent import planner_agent, WebSearchItem, WebSearchPlan
from search_agent import search_agent
from writer_agent import writer_agent, ReportData
from email_agent import email_agent


@dataclass
class SearchResult:
    """
    Represents one web search output, plus metadata for debugging and quality control.
    """
    query: str  # the query to search for
    reason: str
    summary: str  # the summary of the search
    duration_s: float  # the duration of the search
    error: Optional[str] = None  # the error of the search


@dataclass
class ProgressEvent:
    """
    A structured progress event you can stream to UI.
    In Gradio, you can stringify this or format it to markdown.
    """
    stage: str  # the stage of the research process
    message: str  # the message to display
    done: Optional[int] = None  # the number of completed tasks
    total: Optional[int] = None  # the total number of tasks
    data: Any = None  # the data to display


class ResearchManager:
    """
    Main orchestrator for deep research.

    Tuning knobs:
    - max_concurrency: how many web searches run at once
    - search_timeout_s: per-search timeout
    - retries: retry count for transient failures
    """

    def __init__(  # initializes the ResearchManager class
        self,
        max_concurrency: int = 5,
        search_timeout_s: int = 45,
        retries: int = 2,
    ) -> None:
        self.max_concurrency = max_concurrency  # sets the maximum concurrency
        self.search_timeout_s = search_timeout_s  # sets the search timeout
        self.retries = retries  # sets the number of retries for transient failures
        self._sem = asyncio.Semaphore(max_concurrency)  # sets the semaphore

    async def run(  # runs the deep research process
        self,
        query: str,
        send_email: bool = True,  # sets whether to send the email
        max_searches: Optional[int] = None,  # ✅ NEW: limit number of searches (from UI slider)
    ) -> AsyncGenerator[str, None]:
        """
        Runs the deep research process as an async generator.

        NOTES:
        - Yields strings because Gradio's streaming output works smoothly with text.
        - Internally we use ProgressEvent objects for structure, then format them.
        - max_searches allows the UI to limit how many searches actually run.
        """
        trace_id = gen_trace_id()  # generates a trace ID

        with trace("Research trace", trace_id=trace_id):
            trace_url = f"https://platform.openai.com/traces/trace?trace_id={trace_id}"  # generates a trace URL
            yield self._to_md(ProgressEvent("trace", "Trace created", data={"trace_url": trace_url}))

            yield self._to_md(ProgressEvent("plan", "Planning searches..."))
            search_plan = await self.plan_searches(query)  # plans the searches using the planner_agent

            # ✅ NEW: apply search depth limit AFTER planning, BEFORE running searches
            if max_searches is not None:
                search_plan.searches = search_plan.searches[:max_searches]

            yield self._to_md(
                ProgressEvent(
                    "plan",
                    f"Planned {len(search_plan.searches)} searches.",
                    data=search_plan.model_dump()
                )
            )

            yield self._to_md(ProgressEvent("search", "Searching...", done=0, total=len(search_plan.searches)))
            search_results = await self.perform_searches(  # performs the searches using the search_agent
                search_plan,
                progress_cb=lambda ev: ev,  # placeholder; see below
            )
            yield self._to_md(ProgressEvent("search", "Searches complete.", data={"count": len(search_results)}))

            yield self._to_md(ProgressEvent("write", "Writing report..."))
            report = await self.write_report(query, search_results)  # writes the report using the writer_agent
            yield self._to_md(ProgressEvent("write", "Report written."))

            if send_email:
                yield self._to_md(ProgressEvent("email", "Sending email..."))
                email_result = await self.send_email(report)  # sends the email using the email_agent
                yield self._to_md(ProgressEvent("email", "Email sent.", data=email_result))
            else:
                yield self._to_md(ProgressEvent("email", "Email skipped (send_email=False)."))

            # Final report output (markdown)
            yield "\n\n---\n\n" + report.markdown_report

    async def plan_searches(self, query: str) -> WebSearchPlan:  # plans the searches using the planner_agent
        """
        Calls planner_agent to create a WebSearchPlan.
        """
        result = await Runner.run(planner_agent, f"Query: {query}")  # runs the planner_agent
        return result.final_output_as(WebSearchPlan)

    async def perform_searches(  # performs the searches using the search_agent
        self,
        search_plan: WebSearchPlan,
        progress_cb: Optional[Callable[[ProgressEvent], Any]] = None,
    ) -> list[SearchResult]:
        """
        Runs all searches concurrently with a limit.
        Uses asyncio.as_completed to stream results as they finish.

        NOTE:
        - If you want *live streaming* per-search into Gradio, you can move the yield
          into this method by making it an async generator too.
        """
        tasks = [asyncio.create_task(self._search_with_controls(item)) for item in search_plan.searches]  # creates tasks
        results: list[SearchResult] = []

        done = 0  # number of completed tasks
        total = len(tasks)  # total tasks

        for task in asyncio.as_completed(tasks):
            r = await task  # waits for the task to complete
            results.append(r)
            done += 1

            if progress_cb:
                progress_cb(ProgressEvent("search", f"Completed: {r.query}", done=done, total=total, data=r))

        return results

    async def _search_with_controls(self, item: WebSearchItem) -> SearchResult:
        """
        Runs a single web search with:
        - concurrency control (Semaphore)
        - timeout
        - retries + exponential backoff
        """
        async with self._sem:
            start = time.time()
            payload = f"Search term: {item.query}\nReason for searching: {item.reason}"

            for attempt in range(self.retries + 1):
                try:
                    result = await asyncio.wait_for(
                        Runner.run(search_agent, payload),
                        timeout=self.search_timeout_s,
                    )
                    return SearchResult(
                        query=item.query,
                        reason=item.reason,
                        summary=str(result.final_output),
                        duration_s=time.time() - start,
                        error=None,
                    )
                except Exception as e:
                    err = f"{type(e).__name__}: {e}"
                    if attempt >= self.retries:
                        return SearchResult(
                            query=item.query,
                            reason=item.reason,
                            summary="",
                            duration_s=time.time() - start,
                            error=err,
                        )
                    await asyncio.sleep(0.5 * (2 ** attempt))

    async def write_report(self, query: str, search_results: list[SearchResult]) -> ReportData:
        """
        Calls writer_agent to create the final report.
        """
        summarized = [
            {
                "query": r.query,
                "reason": r.reason,
                "summary": r.summary,
                "error": r.error,
                "duration_s": r.duration_s,
            }
            for r in search_results
        ]

        payload = f"Original query: {query}\nSearch results (structured): {summarized}"
        result = await Runner.run(writer_agent, payload)
        return result.final_output_as(ReportData)

    async def send_email(self, report: ReportData) -> dict:
        """
        Calls email_agent to send the report.
        """
        result = await Runner.run(email_agent, report.markdown_report)
        return {"status": "sent", "agent_output": str(result.final_output)}

    def _to_md(self, ev: ProgressEvent) -> str:
        """
        Formats a ProgressEvent into readable markdown (nice for Gradio).
        """
        parts = [f"**[{ev.stage.upper()}]** {ev.message}"]
        if ev.done is not None and ev.total is not None:
            parts.append(f"`{ev.done}/{ev.total}`")
        if isinstance(ev.data, dict) and "trace_url" in ev.data:
            parts.append(f"\n\nTrace: {ev.data['trace_url']}")
        return " ".join(parts)
