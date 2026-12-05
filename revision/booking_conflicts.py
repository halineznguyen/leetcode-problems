def booking_conflicts(bookings):
    bookings.sort()
    for i in range(len(bookings) - 1):
        if bookings[i][1] > bookings[i + 1][0]:
            return True
    return False

bookings = [(13, 15), (9, 11), (11, 12), (14, 16)] 
print(booking_conflicts(bookings))