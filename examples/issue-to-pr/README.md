# Example: enforcing a request body limit

These issue and PR excerpts illustrate how to report evidence in a fictional project. They are not test results from this repository.

## Issue #42: return 413 for oversized requests

**Problem and goal:** The endpoint sometimes reports an oversized body as an incomplete read. Clients need to know whether to send a smaller body or retry the same request.

**Decision and boundaries:** Keep the existing limit of N bytes. Authenticate before reading the body. Return 413 for oversized bodies and never store truncated content. Continue returning 400 for incomplete bodies. Preserve normal writes and acknowledgments.

**Acceptance criteria:**

- For an authenticated request with otherwise valid content, store a body of N bytes exactly once. Return 413 for N+1 bytes and create no record.
- Apply the same limit to streamed requests with no declared length. If the read stops prematurely within the limit, return 400 and create no record.
- Do not read the body if authentication fails. Verify the order of reads and writes and the actual stored data, not just response codes.

## Execution

The change affects what gets persisted, so it requires team execution. The implementer first reproduces the misclassification, then checks each boundary in turn. The main agent updates the request handling rules in the current Spec. An independent reviewer checks the implementation, tests, and documentation against a fixed baseline and confirms that streaming cannot bypass the limit.

## PR: distinguish oversized bodies from incomplete reads

**Related issue:** #42. Deployment acceptance is still pending, so the PR links to the issue without closing it on merge.

**Delivered behavior:** Oversized bodies now consistently return 413. Incomplete reads still return 400. Normal writes and the order of authentication and body reads are unchanged.

**Verification** for example candidate `abc1234`:

| Check | Result and limitations |
| --- | --- |
| Local HTTP server with an isolated database | Requests with bodies of N+1 bytes returned 413 with or without a declared length. An incomplete read returned 400. None of the three failures created a record. A valid N-byte body was stored once. |
| Request body with a read counter | The read count was zero when authentication failed. This does not establish gateway behavior. |
| Independent review | The candidate passed both the contract and project standards checks. |
| Production gateway | Unverified pending deployment acceptance. |

If the original Spec already guaranteed all these outcomes, the fix would simply restore that contract. Cite the existing clause instead of adding a repair history to the Spec.
