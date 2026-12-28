# Product Adoption Pilot Design

The pilot compares changes in a continuous example usage measure across 16 fictional clusters. Assignment is randomized at cluster level. The script summarizes cluster mean changes and their difference with a standard error.

Run `python evaluate.py` using Python 3. Outputs are in `outputs/`. These are simulated results. The standard error is illustrative and does not account for missing data or small-sample inference.

## Pilot plan

1. Define the product, eligible farms and the primary adoption measure before assignment.
2. Select clusters, check baseline balance and assess sample size and minimum detectable effect.
3. Randomize clusters, record allocation and monitor delivery and contamination.
4. Collect baseline and endline measures consistently. Track attrition and adverse feedback.
5. Compare changes by assigned group. Use an analysis appropriate to the actual design and missingness.
6. Review results alongside implementation costs and farmer feedback before deciding whether to scale.
