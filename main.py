#mod1_dataproj_redo_05282026
#Anthony L. Rodriguez


import statistics

def output_data(list):
    print("Mean:  ", statistics.mean(list))
    print("Median:", statistics.median(list))
    print("STD:   ", statistics.stdev(list))
    print()

def list_bldr(list):
    if list[1] == "Spring 2016":
        spring_2016.append(eval(list[2]))
    else:
        fall_2016.append(eval(list[2]))

filename = "sample_grades.csv"
fl_opn = open(filename)

fall_2016 = []
spring_2016 =[]



for row in fl_opn:
    list = row.rstrip().split(",")
    list_bldr(list)

fl_opn.close() 



output_data(spring_2016)
output_data(fall_2016)
