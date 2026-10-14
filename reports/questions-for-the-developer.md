
## Leaderboards

- Which division index is Bronze, Silver and Gold (`_T_LEAD/T0..T2`) and which raid
  tier is Beginner, Veteran and Nightmare (`_RD_LEAD/R0..R2`)? The client names them
  through `TournyStuff[23]`; the mapping is not read.
- Is a leaderboard document's `d` stored as an array or as a map keyed `"0"`, `"1"`?
  Both are accepted; no live document has been read.
- Is Pet Power in the raid entry's pet list, or computed by the server?
