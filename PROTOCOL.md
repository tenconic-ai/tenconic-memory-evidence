# Measurement protocol

## Study conditions

On 5 October 2026, the recorded experiment used 24 synthetic customer-support event/document records and 16 questions about policy state, history, corrections, invalidation and customer scope. All five configurations answered the same questions using the same local answer model and machine. Tenconic supplied context for the current state. Chroma K=1, K=4 and K=12 supplied up to K eligible original records. The eligible-originals control supplied all eligible originals. K is a maximum record count. The study used declared event metadata and did not test extraction from unrestricted natural language.

The comparison applies to the recorded retrieval setup using original records. Detailed retrieval settings, original records, questions, prompts, answers and machine/runtime details are not in this aggregate package.

## Published measures

There were three completed answer calls per question and configuration. Input token means use all 48 calls per configuration. `first_content_ms` measures from retrieval/state-lookup start to first streamed answer content, and `completion_ms` from that same start to the completed answer. The published timing totals sum the median of the three repeats for each of 16 questions. Dividing each sum by 16 gives the corresponding mean. Timing excludes fixture preparation, indexing and startup, but includes retrieval and answer generation. It does not isolate retrieval speed.

`whole_review_questions` counts questions for which the study judged both the complete answer and its source use correct. Review labels were consistent across repeats. The study team reviewed the results. One fixture wording ambiguity was recorded separately in the study and was not counted as a definite answer failure.

The results describe this synthetic workload and local execution. They do not establish human integration cost, monetary savings, general model independence, or an independent rerun of the engine.
