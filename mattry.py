import matplotlib.pyplot as plt

x_values = range(1, 1001)
y_values = [x**2 for x in x_values]

plt.style.use('seaborn-v0_8-poster')
fig, ax = plt.subplots()
ax.scatter(x_values, y_values, s = 10, c=y_values, cmap = plt.cm.Reds )

#Set the chart title and label axes.
ax.set_title("Square Numbers", fontsize = 28)
ax.set_xlabel("Value", fontsize = 15)
ax.set_ylabel("Square of value", fontsize = 15)

#Set size of tick labels.
ax.tick_params(labelsize = 14)

#Set the range for each axis
ax.axis([0, 1100, 0, 1_100_000])
ax.ticklabel_format(style = 'plain')

plt.savefig('view.png')