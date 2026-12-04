def better_than_average(class_points, your_points):
    class_total = 0
    count = 0
    for i in class_points:
        class_total+=i
        count+=1
    class_avg = class_total/count
    return your_points>class_avg