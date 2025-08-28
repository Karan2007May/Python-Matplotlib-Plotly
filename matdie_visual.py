from die import Die
import matplotlib.pyplot as plt


#Create a D6 and D10.
die_1 = Die()
die_2 = Die(10)

#Make some rolls, and store results in a list.
results = [(die_1.roll()+die_2.roll()) for _ in range(5000)]


#Analyze the results.
max_result = die_1.num_sides + die_2.num_sides
poss_results = range(2, max_result+1)
frequencies = [results.count(value) for value in poss_results]


#Visualize the results.
plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(20, 10))
ax.bar(poss_results, frequencies, color='aqua')

#Further customize chart.
ax.set_title("Results of Rolling a D6 and a D10 50,000 Times", fontsize=24, fontweight= 'bold', fontstyle= 'oblique')
ax.set_xlabel("Result", fontsize=14, fontweight= 'bold')
ax.set_ylabel("Frequency of Result", fontsize=14, fontweight= 'bold')
ax.tick_params(labelsize = 10)
ax.set_xticks(ticks = poss_results)


plt.show()