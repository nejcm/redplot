---
description: Sort categories and pie slices in Blood before plotting with redplot and group small slices into an Other bucket.
---

# Sorting and "Other"

A chart draws categories and slices in the order in which they first appear. So put your rows in the order you want before you pass them in.

Both examples use these rows:

<<< ../../demo/src/recipes.blood#rows

## Largest first

Sort by the value, with a minus sign to put the largest first. On [horizontal bars](../charts/horizontal-bar), the first row is at the top.

<<< ../../demo/src/recipes.blood#sort

Leave categories with an order of their own, such as months or age groups, as they are.

## Merge small values into "Other"

Give every small row the same name, `"Other"`. A [pie](../charts/pie) adds up rows with the same name, and a [click](./tooltips-and-clicks#clicks) on the slice gives all of them.

<<< ../../demo/src/recipes.blood#other

This merges everything under 5% of the total. Because the rows are sorted first, "Other" comes last, unless your rows already have a larger "Other" for the small ones to join. A single small row is renamed too, so lower the limit if its name matters. The recipe is for values of zero or more: the total leaves out the rest, as a pie does.

For bars, add `place: .Grouped`, so that rows with the same name [make one bar](../charts/bar#groups-and-stacks). If some values are negative, do not merge them: they would cancel out the others.
