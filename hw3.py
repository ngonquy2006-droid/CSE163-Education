# Your file header here!
"""
Quy Ngo
CSE 163 AG
Homework 3: Education
10/29/2026

"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set the theme for Seaborn here!
sns.set_theme()


def read_education_data(dataset_filepath: str) -> pd.DataFrame:
    """Reads the education dataset at the given dataset filepath (str)
    and returns it as a DataFrame with the index and missing values
    needed for this assignment."""
    # ***** DO NOT MODIFY ***** #
    return pd.read_csv(
        dataset_filepath,
        na_values=["---"],
        index_col=["Year", "Sex", "Min degree"]
    ).sort_index(level="Year", sort_remaining=False)
    # ***** DO NOT MODIFY ***** #


# Define your functions here
def compare_bachelors_year(data: pd.DataFrame, year: int) -> pd.Series:
    """
    Returns a two-row Series of the total percentage of men and women
    who earned at least a bachelor's degree in the given year.
    """
    df = data.loc[(year, ["M", "F"], "bachelor's"), "Total"]

    return df


def mean_min_degrees(data: pd.DataFrame,
                     start_year: int = None,
                     end_year: int = None,
                     category: str = "Total") -> pd.Series:
    """
    Returns a Series of average percentage of educational attainment for a
    minimum degree, of a specific demographic category that belong to sex A,
    within the given timespan. If unspecified, the years is default as None,
    while category is default to "Total"
    """
    df = data.loc[(slice(start_year, end_year), "A"), category]

    return df.groupby("Min degree").mean()


def line_plot_min_degree(data: pd.DataFrame,
                         min_degree: str) -> sns.FacetGrid:
    """
    Plots a line plot of total percentage for students with sex A to earned
    a specified minimum degree
    """
    plot_df = data.loc[(slice(None), "A", min_degree), ["Total"]]

    plot = sns.relplot(data=plot_df, x="Year", y="Total", kind="line",)
    plot.set(xlabel="Sex", ylabel="Percentage",
             title=f"Percentage earning {min_degree} over time")

    plt.savefig("line_plot_min_degree.png", bbox_inches="tight")


def bar_plot_high_school(data: pd.DataFrame, year: int) -> None:
    """
    Comparing the total percetange of sex F, M, and A, that earned a minimum
    degree of high school in a given year
    """
    df = data.loc[(year, ["A", "M", "F"], "high school"), ["Total"]]
    
    plot = sns.catplot(data=df, x="Sex", y="Total", hue="Sex",
                       kind="bar", legend=False)
    plot.set(xlabel="Sex", ylabel="Percentage",
             title=f"High school completion in {year}")

    plt.savefig('bar_plot_high_school.png', bbox_inches='tight')


def main():
    # ********* DO NOT MODIFY ********* #
    data = read_education_data("nces-ed-attainment.csv")
    # ***** DO NOT MODIFY (above) ***** #

    # Call your functions here
    print(compare_bachelors_year(data, 1980))

    print(mean_min_degrees(data, 2000, 2010))

    line_plot_min_degree(data, "bachelor's")

    bar_plot_high_school(data, 2009)


if __name__ == '__main__':
    main()
