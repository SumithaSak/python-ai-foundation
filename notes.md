# Week 1: Python Core Foundations for AI Engineering

## 1. Lists vs. Tuples
Lists are mutable, dynamically sized collections ideal for accumulating variable-length data like document chunks or streaming tokens, whereas tuples are immutable, fixed-length records suited for passing structured data like `(user_id, timestamp, embedding_hash)` safely across pipeline stages. Because tuples cannot be modified after creation, Python allocates a smaller, fixed memory block and allows them to be hashed as dictionary keys or set elements.

## 2. Dictionaries vs. Sets
Sets and dictionaries use hash tables under the hood to achieve O(1) constant-time lookups, making them vastly faster than O(n) list scans when deduplicating millions of document IDs or caching embeddings before calling an LLM API. Because lookup relies on computing a consistent memory address from an object's hash, only immutable types (like strings, integers, and tuples) can serve as set elements or dictionary keys.

## 3. Mutable Default Arguments (`history=[]` vs. `history=None`)
Default parameter values in Python are evaluated once at function definition time rather than per call, meaning a mutable default like `history=[]` shares a single list in memory across all invocations and leaks conversation state between users. Initializing the default to `None` and instantiating a fresh list inside the function body ensures every request receives an isolated memory allocation.

## 4. Function Scope (LEGB & Closures)
Python resolves variable lookups in Local, Enclosing, Global, and Built-in (LEGB) order, allowing inner functions to read outer configuration variables seamlessly while treating any assignment (`=`) as a brand-new local variable by default. Reassigning an outer variable without `nonlocal` (or `global`) triggers an `UnboundLocalError`, though in production AI services, explicit class attributes are preferred over closure mutation for clarity and thread safety.

## 5. Error Handling (`try/except` & Fail-Fast Design)
Catching specific exceptions like `RateLimitError` or `TimeoutError` lets an AI service apply targeted recovery strategies such as exponential backoff, whereas catching a bare `Exception` silently swallows code bugs and corrupts downstream data. When an unrecoverable error occurs, exceptions should only be caught to log diagnostic context (such as the failing document or prompt ID) and immediately re-raised with `raise` so the orchestrator fails loudly.