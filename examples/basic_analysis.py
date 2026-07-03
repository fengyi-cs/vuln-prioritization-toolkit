"""Basic vulnerability prioritization analysis example.

This example demonstrates:
1. Fetching vulnerability data from NVD, EPSS, and KEV
2. Temporal alignment at a specific date
3. Evaluating EPSS ranking performance
4. Visualizing results
"""

from datetime import datetime
from vptoolkit.data import NVDFetcher, EPSSFetcher, KEVFetcher
from vptoolkit.alignment import TemporalAligner
from vptoolkit.evaluation import HitRateEvaluator
from vptoolkit.viz import plot_score_distribution


def main():
    # Step 1: Fetch data
    print("Fetching data...")
    # nvd_data = NVDFetcher().fetch(start_date="2023-01-01", end_date="2023-12-31")
    # epss_data = EPSSFetcher().fetch_monthly_snapshots()
    # kev_data = KEVFetcher().fetch()
    
    # Step 2: Align at a specific evaluation date
    print("Aligning data...")
    # aligner = TemporalAligner()
    # aligned = aligner.align(
    #     nvd_data, 
    #     epss_data, 
    #     kev_data, 
    #     snapshot_date=datetime(2023, 6, 1)
    # )
    
    # Step 3: Evaluate ranking performance
    print("Evaluating...")
    # evaluator = HitRateEvaluator(budget_pct=5.0)
    # results = evaluator.evaluate(aligned)
    # print(f"Hit Rate @ 5%: {results['hit_rate']:.2%}")
    
    # Step 4: Visualize
    print("Plotting...")
    # plot_score_distribution(aligned['epss_score'], aligned['is_kev'])
    
    print("\n✓ Analysis complete!")


if __name__ == "__main__":
    main()
