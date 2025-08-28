import plotly.graph_objects as go
import numpy as np

from random_walk import RandomWalk

#Keep making new walks, as long as the program is active.
while True:
    #Make a random walk.
    rw = RandomWalk(50_000)
    rw.fill_walk()

    #Plot the points in the walk.
    fig = go.Figure(data=go.Scatter(
        x = rw.x_values,
        y = rw.y_values,
        mode = 'markers',
        name = 'Random Walk', 
        marker = dict(
             color=np.arange(50000),
        size=1,
        colorscale='Blues',
        showscale= False,
        )
    ))
    
    

    #Emphasize the first and last points.
    fig.show()

    keep_running = input("Make another walk? (y/n): ").lower()
    if keep_running == 'n':
        break