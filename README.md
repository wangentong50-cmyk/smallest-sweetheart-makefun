# Smallest Sweetheart — make.fun entry

A tiny Python 3.13 program (standard library only) that answers one
conversation turn per run. It reads `/input/<id>.in` and writes
`/output/<id>.out`: a warm reply using the user's name, a word from
their mood's list and the names of the history lines the message
brings up, plus a `remember` list holding every name the message gives.

Revised: the entry passes the kit checker's 10 public cases and 23
synthetic edge cases, and grade-local scores 100/100; the compressed
repository is 612 bytes, with the 14-line program at 584 bytes.
