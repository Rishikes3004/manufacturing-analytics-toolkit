import argparse, pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def imr_limits(values):
    x = np.array(values, dtype=float)
    # Individuals
    mean = x.mean()
    mr = np.abs(np.diff(x))
    d2 = 1.128  # for MR of size 2
    mr_bar = mr.mean() if len(mr)>0 else 0.0
    sigma = mr_bar / d2 if d2>0 else 0.0
    ucl = mean + 3*sigma
    lcl = mean - 3*sigma
    return mean, lcl, ucl

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--csv', required=True)
    ap.add_argument('--value', required=True)
    args = ap.parse_args()

    df = pd.read_csv(args.csv)
    x = df[args.value].values
    mean, lcl, ucl = imr_limits(x)

    plt.figure()
    plt.plot(x, marker='o')
    plt.axhline(mean, linestyle='--')
    plt.axhline(ucl, linestyle=':')
    plt.axhline(lcl, linestyle=':')
    plt.title('I-Chart')
    plt.xlabel('Sample')
    plt.ylabel(args.value)
    plt.tight_layout()
    plt.savefig('i_chart.png')
    print(f"Mean={mean:.2f}, LCL={lcl:.2f}, UCL={ucl:.2f}")

if __name__ == '__main__':
    main()
