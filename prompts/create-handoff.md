# Create a Cross-Agent Handoff

Create a material Agentic Brain handoff from the current work.

1. Identify relevant BizSpec(s).
2. Identify originating_session_id and coordinator_session_id; they may differ.
3. Determine Work Mode and optional Work Area / Option Track.
4. Verify/reconcile CURRENT.
5. Reserve target_session_id in SESSION INDEX before send.
6. Retrieve only the smallest authoritative context.
7. Create `AB-HO-<sequence>`.
8. Pin revision_id plus modified_time after final pre-send writes.
9. Record target_capabilities separately from write_authority.
10. For EXPLORE, state option_track and option_output_destination when persistence is useful.
11. Compile the contract into the shortest reliable target prompt.
12. Persist only material handoffs.

Do not copy the source conversation. Do not fabricate capabilities, IDs, links, permissions, or access.
