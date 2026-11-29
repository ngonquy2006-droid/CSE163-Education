# Education Data Analysis

1. While writing test cases, one of your coworkers noticed that some calls to `mean_min_degrees` produce `NaN` values and wanted your opinion on whether or not this is a bug with the function. Here is the code she used (assume `data` refers to the education dataset returned by `read_education_data`):

```python
mean_min_degrees(data, category="Pacific Islander")
```

**Using what you know about the data, explain why a `NaN` value appears in the result of your coworker's code cell.**

NaN is short for 'not a number', which indicated that the value does not existed. In this case, for the "Pacific Islander" catergory in the dataset, there are certain cell that is just missing, and so was automatically converted into Nan.

2. Between the scatter plot and the bar plot for the high school completion visualization, **which visualization do you prefer, and why?** Be sure to include at least one reference to the reading to support your answer.

Bar chart, it is more identifiable at first glance. According to the reading, since the bars share a common baseline, we have can easily compare the small difference in height. While a scatter plot would require the viewers to perform more tasks in order to be interpret correctly, such as a more awareness of the x-y coordinate plane.

3. **Describe a possible bias present in this dataset and why it might have occurred.** You may refer to the original data source, or look up any outside information to support your answer. If you are using additional sources, make sure to list them as part of your answer. We do not require formal citations, but your sources should be specific so that a staff member can find them! (i.e., don't say something broad like "Wikipedia")

Asian, Pacific Islander, and American Indian seems to have missing data more than the others. I am not well-versed in this topic, but I'm speculated it was because the proportional population of those demographics is much smaller, so there are perhaps less oversight, few data is collected or even collect any at all.