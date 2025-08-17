import argparse, pandas as pd
import matplotlib.pyplot as plt

def build_pareto(df, category, value):
    g = df.groupby(category, as_index=False)[value].sum().sort_values(value, ascending=False)
    g['cum_pct'] = g[value].cumsum()/g[value].sum()*100
    return g

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--csv', required=True)
    ap.add_argument('--category', required=True)
    ap.add_argument('--value', required=True)
    args = ap.parse_args()

    df = pd.read_csv(args.csv)
    g = build_pareto(df, args.category, args.value)

    fig, ax1 = plt.subplots()
    g.plot(x=args.category, y=args.value, kind='bar', ax=ax1)
    ax2 = ax1.twinx()
    ax2.plot(g['cum_pct'].values, marker='o')
    ax2.set_ylabel('Cumulative %')
    ax1.set_ylabel('Count')
    ax1.set_xlabel(args.category)
    ax1.set_title('Pareto Analysis')
    plt.tight_layout()
    plt.savefig('pareto.png')
    print(g.to_string(index=False))

if __name__ == '__main__':
    main()
