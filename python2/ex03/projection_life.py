import matplotlib.pyplot as plt
import pandas as pd
from load_csv import load


def ft_aff_pop(dataa: pd.DataFrame, dat: pd.DataFrame):
    """create a graph"""
    dataa_country = dataa[["country", "1900"]]
    dat_pib = dat[["country", "1900"]]
    mergeed = pd.merge(dataa_country, dat_pib, on="country",
                       suffixes=("pays", "pib"))
    mergeed["1900pays"] = pd.to_numeric(mergeed["1900pays"], errors="coerce")
    mergeed["1900pib"] = pd.to_numeric(mergeed["1900pib"], errors="coerce")
    mergeed = mergeed.dropna()
    plt.figure(figsize=(12, 10))
    plt.scatter(mergeed["1900pib"], mergeed["1900pays"])
    plt.title("1900")
    plt.xlabel("Gross domestic product")
    plt.ylabel("Life Expectancy")
    plt.ylim(18, 55)
    plt.xscale("log")
    plt.xlim(300, 10000)
    plt.show()
    return


def main():
    dataa = load("../ex01/life_expectancy_years.csv")
    dat = load("../income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
    ft_aff_pop(dataa, dat)
    return


if __name__ == '__main__':
    main()
