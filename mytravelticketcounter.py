def get_text_input(prompt):
    value = input(prompt).strip() 
    return value


def get_price_input(prompt):
    while True:
        value = input(prompt).strip()
        try:
            price = float(value)
            if price < 0:
                raise ValueError
            return price
        except ValueError:
            print("Please enter a valid non-negative number")


def create_ticket(index):
    print(f"\nEnter details for ticket {index}:")
    name = get_text_input("  Passenger name: ")
    origin = get_text_input("  Origin city: ").title()
    destination = get_text_input("  Destination city: ").title()
    travel_date = get_text_input("  Travel date: ")
    seat_class = get_text_input("  Seat class (economy/business): ").capitalize()
    price = get_price_input("  Ticket price: ")
    description = f"Ticket for {name} from {origin} to {destination} on {travel_date}."
    return {
        "name": name,
        "origin": origin,
        "destination": destination,
        "travel_date": travel_date,
        "seat_class": seat_class,
        "price": price,
        "description": description,
    }


def display_ticket(ticket, index=None):
    prefix = f"Ticket {index}:" if index is not None else "Ticket:"
    print(f"\n{prefix}")
    print(f"  Passenger: {ticket['name']}")
    print(f"  Origin: {ticket['origin']}")
    print(f"  Destination: {ticket['destination']}")
    print(f"  Travel date: {ticket['travel_date']}")
    print(f"  Seat class: {ticket['seat_class']}")
    print(f"  Price: ${ticket['price']:.2f}")
    print(f"  Description: {ticket['description']}")
    print(f"  Origin uppercase: {ticket['origin'].upper()}")
    print(f"  Destination lowercase: {ticket['destination'].lower()}")


def total_cost(tickets):
    return sum(ticket["price"] for ticket in tickets)


def compare_ticket_prices(ticket1, ticket2):
    price1 = ticket1["price"]
    price2 = ticket2["price"]
    if price1 < price2:
        return "Ticket 1 is cheaper than Ticket 2."
    elif price1 > price2:
        return "Ticket 1 is more expensive than Ticket 2."
    else:
        return "Both tickets have the same price."


def compare_destinations(ticket1, ticket2):
    dest1 = ticket1["destination"]
    dest2 = ticket2["destination"]
    if dest1 == dest2:
        return "Both tickets go to the same destination."
    if dest1 < dest2:
        return f"{dest1} comes before {dest2} alphabetically."
    return f"{dest2} comes before {dest1} alphabetically."


def swap_ticket_prices(ticket1, ticket2):
    ticket1["price"], ticket2["price"] = ticket2["price"], ticket1["price"]


def main():
    print("My Travel Ticket Counter")
    print("Store ticket details, calculate total cost, compare values, and swap prices.")

    ticket1 = create_ticket(1)
    ticket2 = create_ticket(2)

    display_ticket(ticket1, 1)
    display_ticket(ticket2, 2)

    tickets = [ticket1, ticket2]
    total = total_cost(tickets)
    print(f"\nTotal cost for both tickets: ${total:.2f}")
    print(compare_ticket_prices(ticket1, ticket2))
    print(compare_destinations(ticket1, ticket2))

    swap_answer = get_text_input("\nDo you want to swap the two ticket prices? (yes/no): ").lower()
    if swap_answer in ("y", "yes"):
        swap_ticket_prices(ticket1, ticket2)
        print("Prices have been swapped.")
        display_ticket(ticket1, 1)
        display_ticket(ticket2, 2)
        total_after_swap = total_cost(tickets)
        print(f"Total cost after swap: ${total_after_swap:.2f}")
    else:
        print("No swap performed.")


if __name__ == "__main__":
    main()
