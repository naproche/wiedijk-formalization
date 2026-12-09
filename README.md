# Readable Autoformalization

Recent spectacular results in automated
We are pleased to announce a new approach to automated theorem proving that prioritizes human readability and inspectability. While recent developments in automated formalization, particularly those leveraging the Lean proof , have achieved spectacular results, they often suffer from a critical limitation: the resulting formalizations are difficult for humans to read and verify. Consequently, it becomes challenging to determine whether the mathematical intentions of the original proofs align with their formal counterparts.

To address this gap, we propose the use of Controlled Natural Languages (CNLs) as an intermediary layer in the formalization pipeline. By generating formalizations from a readable CNL—which itself constitutes a formal language—we aim to bridge the divide between natural language intuition and machine logic, thereby facilitating transparent verification.

In this communication, we report on an initial experiment utilizing Naproche, a CNL specifically designed for mathematical texts. Our system employs an AI agent (Claude) to autoformalize a substantial portion of the Wiedijk 100 Theorems. The process generates two outputs:

Naproche autoformalizations of most of Freek Wiedijk's list of 100 Theorems. Starting from a few existing Naproche examples, Claude Fable 5.2 and Opus 5.5 autonomously write proof-checked Naproche files (XXX.ftl.tex) and typeset pdf. The human only chooses formalization tasks, generated files have not been altered.
