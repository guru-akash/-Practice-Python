movie_timing = ["10.00 AM", "12.30 PM", "3.00 PM", "6.30 PM"]
ticket_price = 250
gst = 20

print("\n------ Movie Timings ------")
for i, time in enumerate(movie_timing, start=1):
    print(f"{i}. {time}")

print("\nTicket Price:", ticket_price)
print("GST Per Person:", gst)

timing = int(input("\nSelect Movie Timing (1-4): "))
no_of_people = int(input("Enter Total Number of People: "))

total_ticket_price = no_of_people * ticket_price
total_gst = no_of_people * gst
grand_total = total_ticket_price + total_gst

print("\n------ Booking Details ------")
print("Selected Movie Time:", movie_timing[timing - 1])
print("Number of People:", no_of_people)
print("Ticket Cost:", total_ticket_price)
print("GST:", total_gst)
print("Grand Total:", grand_total)
