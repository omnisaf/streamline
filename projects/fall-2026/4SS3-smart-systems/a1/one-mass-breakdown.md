---
title: One mass, step by step (state space)
type: study-note
status: active
created: 2026-10-16
tags: [project/fall-2026, 4SS3, state-space]
---

# One mass, step by step

Tonight's one example. Read once, then try to write it from memory.
Related: [[projects/fall-2026/4SS3-smart-systems/README|4SS3]] · A1 guide: `a1/a1-study-guide.pdf`

## 0. Units (fix in your notes)
- **Force** is in **N**. 1 N = 1 kg·m/s².
- **N/m is not force.** It is the unit of the **spring constant K**: newtons of pull for each metre of stretch.
- **N·s/m** is the unit of the **damper c**: newtons of drag for each m/s of speed.

## 1. The picture
One block (mass M). A spring ties it to the wall. A damper (like a shock absorber) also ties it to the wall. You push it with force u.

## 2. Newton: add up the forces
- Your push: **+u**
- Spring pulls back: **−K·x** (more stretch, more pull)
- Damper drags back: **−c·v** (more speed, more drag)

So: **M·a = u − K·x − c·v**

With M = 1, K = 1, c = 1: **a = u − x − v**

## 3. Pick the state
The state is "what you need to know right now to predict the next moment".
For one mass: **position x** and **speed v**. Two numbers. (3 masses → 6 numbers.)

## 4. Write how each state changes
- Position changes by the speed: **ẋ = v**
- Speed changes by the acceleration: **v̇ = −x − v + u**

That is the whole model. The matrices are just this, packed into a grid.

## 5. Pack it into A and B
Each row = one state that changes. Each column = one state that causes it.

| | from x | from v | from u (B) |
|---|---|---|---|
| ẋ = | 0 | 1 | 0 |
| v̇ = | −1 | −1 | 1 |

So A = [0 1; −1 −1] and B = [0; 1].

## 6. Check with matrix maths (row times column)
Top row: [0 1] · [x; v] = 0·x + 1·v = **v** ✓
Bottom row: [−1 −1] · [x; v] = −x − v, then add B·u = 1·u → **−x − v + u** ✓

## 7. Output y = Cx
You want position out? C = [1 0]. That picks x and ignores v.
You want speed out? C = [0 1]. D = 0 (your push does not show up in the output directly).

## 8. Scale to A1 (3 masses)
Same steps per mass. 6 states: x1, x2, x3, v1, v2, v3. A is 6×6.
Only new thing: a spring *between* two masses pulls on **both** by K·(x1 − x2).
