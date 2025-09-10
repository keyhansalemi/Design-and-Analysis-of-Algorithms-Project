# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

def activity_selection(start, end):
    n = len(start)
    activities = sorted(zip(start, end), key=lambda x: x[1])  # Sort by end time

    selected = [0]  # select the first activity
    last_end = activities[0][1]

    for i in range(1, n):
        if activities[i][0] >= last_end:
            selected.append(i)
            last_end = activities[i][1]

    return selected
# Activities A through H
start_times = [0, 3, 1, 5, 3, 5, 6, 8]
end_times   = [4, 5, 6, 7, 8, 9, 10, 11]

selected_indices = activity_selection(start_times, end_times)
activity_labels = ['B', 'C', 'A', 'E', 'D', 'F', 'G', 'H']

print("Selected activities:", [activity_labels[i] for i in selected_indices])