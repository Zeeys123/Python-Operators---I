Math=float(input("Enter the mark of Math:"))
English=float(input("Enter the mark of English:"))
History=float(input("Enter the mark of History:"))
Science=float(input("Enter the mark of Science:"))
Chemistry=float(input("Enter the mark of Chemistry:"))

total=Math+English+History+Science+Chemistry

avg=total/100

perc=avg/100 *100
print=(f"The percentage of the mark is:{perc}")
