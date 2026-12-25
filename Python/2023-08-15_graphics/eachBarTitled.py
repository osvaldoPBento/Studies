#You can use the `plt.text()` function to display the value of each bar at the top. Here's an example that shows how to do this:
import matplotlib.pyplot as plt

# sample data
x = [1, 2, 3, 4]
y = [10, 20, 30, 40]

# create the bar plot
plt.bar(x, y)

# add the text labels
for i, v in enumerate(y):
    plt.text(x[i] - 0.25, v + 0.01, str(v))

# show the plot
plt.show()

#In this example, we loop through the y-values using `enumerate` to get both the index and value of each element. Then we use `plt.text` to add a text label at the x and y position of each bar. The x position is shifted slightly to the left by subtracting 0.25 from the x-value to center the text above the bar. The y position is shifted slightly upwards by adding 0.01 to the y-value to place the text above the bar.

#You can adjust the position of the text labels by changing the values that are added or subtracted from the x and y positions¹. Is there anything else you would like to know? 😊

#Source: MS Bing Chat 2023/08/15
#(1) python - how to show values on top of bar plot - Stack Overflow. https://stackoverflow.com/questions/53066633/how-to-show-values-on-top-of-bar-plot.
#(2) python - How to display the bar value on top of each bar in a grouped .... https://stackoverflow.com/questions/51919113/how-to-display-the-bar-value-on-top-of-each-bar-in-a-grouped-bar-plot.
#(3) matplotlib.pyplot.bar — Matplotlib 3.7.2 documentation. https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.bar.html.
#(4) Bar Plot in Matplotlib - GeeksforGeeks. https://www.geeksforgeeks.org/bar-plot-in-matplotlib/.