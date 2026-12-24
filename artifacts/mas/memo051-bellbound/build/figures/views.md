# WX051 figure checks

The illustrations answer how to read the weekend jumps, why day 8 carries a star and why the higher landing can be coral. The concept map in `mapping.md` covers all 11 topics. The route is a schematic reading guide. Only the separate volume and price scales in `readings` represent measured quantities.

## Views inspected

- The supplied staged `first-jump.jpg` was viewed at full resolution. It matched `build/jump.jpg` byte for byte. Both weekend gaps, four pennants, Purl and the 26 February star were visible.
- Opened both generated PNGs at 2,435 pixels wide. On the first version of the tree, the outgoing connector touched the last letter of Weekends. Moved its start to 237 pt. Checked the corrected view. All six headings, both handoffs, both branches and all labels were clear.
- Inspected the coordinator's `build/r01/page-1.png` and `page-2.png` Poppler views of the PDF. The tree and frame fit on page one and the bars, star, day 15 and shared Monday marker were legible on page two. PyMuPDF measured a width of 487.559 pt per figure, about 360 dpi.
- The coordinator then requested shorter leaf labels for 000-a and 001-b and the explicit sample limit for 002. Archived earlier copies with epoch timestamps and inspected the revised PNG. Its six numbered headings still match the staged memo. The 002 label ends with 13 pt of space. The coordinator handles the final PDF check. The older staged tree differed at the time of `geometry.log`.

## Reproduction and results

Run `src/figures.py` in the scoped tech-writing runtime with the command in its docstring. Python 3.11, Matplotlib 3.11.2 and NumPy 2.4.6 were used. Arial was available. The script sets the local font cache. The SVGs contain outlines so their appearance is independent of the viewing machine's fonts. The editable originals are in Python.

`checks.json` records hashes, canvas sizes, label bounds, contrast and data. No text overlaps or clipped labels were found. Minimum type was 9.8 pt for route and 9.5 pt for readings, with a minimum text contrast ratio of 5.83 to 1. Ruff passed for the generator after replacing the short regular expression option with its full name.

`check_export.py` reads SVG paths independently of the plotter and compares them with Apple CSV rows 2–18. All 17 linear bar heights recover the exact share counts. The first numerical check used exact float equality on subtracted bar positions. With an absolute tolerance of 0.0000000001 pt, every 12.25 pt spacing passed. Day 8 led at 91,287,500 shares, shown as 91.3 million. Day 15 followed at 88,528,500. The star is a locator. The USD scale uses values rounded to cents for display, while game terrain uses raw closes. Both arrows meet at the same point on the $129.09 line. Their lengths are proportional to 63 cents up and 16 cents down. No assumptions about human play or imports are tested.

The unchanged frame, linked examples and prose cover the controls, prior studies and remaining star groups. No requested concept needs another illustration.
