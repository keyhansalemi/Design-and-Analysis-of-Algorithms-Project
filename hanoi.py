# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009
def tower_of_hanoi(n, source_rod, destination_rod, auxiliary_rod):

    # base case for 1 disk
    if n == 1:
        print(f" disk 1 from {source_rod} to {destination_rod} ")
        return

    # step 1: n-1 disk from source to auxiliary
    tower_of_hanoi(n - 1, source_rod, auxiliary_rod, destination_rod)

    # step 2: send the biggest one (n) from source to destination
    print(f" disk {n} from {source_rod} to {destination_rod} ")

    # last step: send n-1 disks from auxiliary to destination
    tower_of_hanoi(n - 1, auxiliary_rod, destination_rod, source_rod)

# test
if __name__ == '__main__':

    number_of_disks = 3

    print(f"steps for {number_of_disks} disks:\n")

    tower_of_hanoi(number_of_disks, 'A', 'C', 'B')