def check_motion(positions):


    first_dist = positions[1] - positions[0]
    
    distances = []
    for i in range(1, len(positions)):
        distances.append(positions[i] - positions[i-1])

    
    if all(d==distances[0] for d in distances):
        print("The object is in uniform motion.")
    else:
        print("The object is in non-uniform motion.")



positions = [0, 10, 25, 30, 40]  
check_motion(positions)