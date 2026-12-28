# Rule for reading refusal texts (fixed before any text was read)

Each item gives the module, the dataset and the error text the module raised, as the driver of the
acceptance matrix caught it. The driver kept at most 600 characters of each text, so some texts end
mid-sentence. No other information is to be used; read no file other than this rule and the texts.

Classify every item into exactly one class:

- **A. names a missing input.** The text says what the session lacks or what the user must supply
  (a table, an omics layer, a metadata column, a level, a tree, a reference, a links or annotation
  file, a parameter), in terms a user of the platform can act on.
- **B. names a condition the data do not meet.** The text says which statistical or design
  precondition fails (too few samples, groups or features; zero variance; a grouping that varies
  within participants; a wrong column type), naming the quantity that fails.
- **C. environment.** The text says that a reference input is not shipped with the platform, or
  that a server could not be reached in this run.
- **D. fault.** The text reads as a software fault: an exception class or a traceback, an internal
  variable or code path, a shape, index or type error, a message that is empty or says nothing, or
  wording a user cannot act on.
- **E. unclear.** You cannot decide between the classes above.

For classes A and B also record whether the text names the specific thing (the column, table, layer,
parameter or quantity), `true` or `false`; for C, D and E record `null`.

Write one JSON list, one object per item, in the order given, and nothing else, to the output path
you were given:

    [{"id": "001", "class": "A", "names_the_thing": true, "note": "at most twelve words"}, ...]

A note is optional for A, B and C and required for D and E (say what makes the text a fault or what
is unclear).
