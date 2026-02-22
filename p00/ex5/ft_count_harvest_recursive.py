def ft_count_harvest_recursive():
    days = input("Days until harvest: ")

    def count(day):
        if (int(day) > 1):
            count(int(day) - 1)
        print("Day", int(day))
    count(days)
    print("Harvest time!")
