# Observed review tests

6 December 2026. Tests run in an isolated `?test=1` browser session; real review choices remain empty.

- Desktop: Accept button changed the remaining count; Reject button worked; Undo restored the previous pending profile.
- Desktop: right keyboard arrow accepted; Skip moved the profile to the skipped state.
- Desktop: dragging right accepted Anamika; dragging left rejected Anushka Rathod. The subsequent visible card and counts confirmed both directions.
- Reload retained decisions. Rebuilding the HTML with 28 qualified entries retained the previous two accepts, one reject and one skip.
- Founders/Creators queue switching worked.
- CSV export control generated three accepted/rejected handles. The CSV preview was inspected: Achintya Hazra and Anamika accepted, Anushka Rathod rejected. The browser download event stalled; an OS-saved download file was not independently confirmed. The CSV preview is available for copying if a browser blocks a download.
- Broken-image test showed “Initials placeholder · portrait did not render” while leaving evidence and controls usable.
- Blank evidence URLs were corrected; absent venture/post links no longer point back to the gallery.
- Mobile responsive viewport: 390 × 844 iframe. Founders/Creators switching, show/hide filters, finance filter, Accept, Reject, Undo and Skip passed using visible state. Native coordinate input was used when nested-frame locator clicks failed.
- Mobile dragging right accepted Shreyaa Kapoor; dragging left rejected Tanisha. Reload preserved the three accepts, two rejects and existing skip. CSV preview contained the five accepted/rejected handles. Broken portraits consistently showed labelled initials.
- Mobile filter selectors initially caused a 3-pixel horizontal overflow. Explicit selector/input widths were added; final overflow recheck is recorded below.
- JSON file picker/update import and backup restore: implemented; interactive file-picker flow not yet verified. HTML source-update persistence was verified separately as above.
- Actual phone hardware and direct file-URL rendering: not verified through these tools.

- Final mobile overflow recheck passed: viewport 375 CSS pixels after scrollbar, document scroll width 375, no overflowing elements with filters open.
- Real review opened after tests: 28 qualified pending, 0 accepts and 0 rejects. Test choices did not enter the real storage namespace.
- Final JavaScript syntax check passed; source-data checks passed for 73 distinct handles, 28 qualified people and all packaged portrait files.
