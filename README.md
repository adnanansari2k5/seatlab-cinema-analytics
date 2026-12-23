# SeatLab · Can 40 empty seats fit 20 pairs?

**Only if the seats line up.** In the example below, both layouts have six booked seats in each of ten rows. The first fits 10 new pairs. The second fits 20.

![Two seat maps with the same occupancy and different group capacity](seatlab.png)

## Try it in 30 seconds

Download [SeatLab.html](SeatLab.html) using GitHub’s download button and open it in your browser. Everything runs offline. Select **Grouped**, then **Shuffle**. Change the group size to three. Click individual seats to model a new booking. **Scattered** restores the original example (seed 1).

## What the numbers mean

Each of 500 synthetic shows has 10 rows of 10 seats. Six seats per row are booked uniformly without replacement. The maximum number of additional seated pairs ranges from 5 to 14 and averages **9.626**. Grouping all six bookings at one end of each row leaves four contiguous seats in every row. This deliberately constructed benchmark sits outside the sample. It is not a predicted sales increase.

A run of five consecutive seats can fit two pairs and one solo visitor. For a group size k, sum floor(run length / k) over free runs. Every group uses k seats in one run, and taking groups from the left reaches that upper bound. Runtime is linear in seat count.

**Operational question:** Would offering a voluntary seat suggestion at checkout preserve more space for groups? Measure completed bookings and customer acceptance before making a change. Existing tickets stay fixed. The simulation ignores real demand, aisles, accessible-seat policies, price and seat preference.

## Reproduce and check

Run from this folder with Python 3.11 and Node 18+.

- `python audit.py` checks all 1,024 ten-seat patterns for each of three group sizes against a recursive solver. It regenerates layouts.csv. Seat strings use 1 for booked, 0 for free. Import A–J as text to keep leading zeros.
- `node test.cjs` checks the embedded JavaScript against all 1,500 Python results and the demo presets. These are logic tests, not a browser rendering test.
- Optional graphic regeneration requires Pillow and matplotlib. Run `python poster.py` after installing those packages.

Adnan Alam · AI-assisted analytics portfolio · All data generated locally. No real cinema or customer records.
