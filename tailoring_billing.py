def validate_price(price_value):
    try:
        price = float(price_value)
    except ValueError:
        raise ValueError("Enter a valid price greater than zero.")

    if not (0 < price < float("inf")):
        raise ValueError("Enter a valid price greater than zero.")

    return price


class TailoringOrder:
    boutique_name = "Boutique Tailoring & Alteration"

    def __init__(self, order_id, customer_type="Standard"):
        cleaned_id = order_id.strip()
        if not cleaned_id:
            raise ValueError("Enter the customer or order ID.")

        self.order_details = (cleaned_id, customer_type)
        self.items = []

    def add_item(self, service, price):
        service_name = service.strip()
        if not service_name:
            raise ValueError("Enter the tailoring service name.")

        valid_price = validate_price(price)
        self.items.append({"service": service_name, "price": valid_price})

    def subtotal(self):
        total = 0.0
        for item in self.items:
            total += item["price"]
        return total

    def discount(self, subtotal_amt):
        return 0.0

    def calculate_bill(self):
        subtotal_amt = self.subtotal()
        discount_amt = self.discount(subtotal_amt)
        after_discount = subtotal_amt - discount_amt
        vat_amt = after_discount * 0.05
        final_total = after_discount + vat_amt
        return (
            round(subtotal_amt, 2),
            round(discount_amt, 2),
            round(vat_amt, 2),
            round(final_total, 2),
        )

    def display_receipt(self):
        if not self.items:
            return "No tailoring services added yet. Please add at least one item."

        subtotal_amt, discount_amt, vat_amt, final_total = self.calculate_bill()
        order_id, customer_type = self.order_details

        lines = [
            f"### {self.boutique_name}",
            f"**Order ID:** {order_id}  ",
            f"**Customer Type:** {customer_type}",
            "",
            "| Service | Price (AED) |",
            "| --- | ---: |",
        ]

        for item in self.items:
            lines.append(f"| {item['service']} | {item['price']:.2f} |")

        lines.extend([
            "",
            f"- **Valid service entries:** {len(self.items)}",
            f"- **Subtotal:** AED {subtotal_amt:.2f}",
            f"- **Discount:** AED {discount_amt:.2f}",
            f"- **VAT (5%):** AED {vat_amt:.2f}",
            f"- **Final Total:** AED {final_total:.2f}",
        ])
        return "\n".join(lines)


class VIPTailoringOrder(TailoringOrder):
    def __init__(self, order_id):
        super().__init__(order_id, customer_type="VIP")

    def discount(self, subtotal_amt):
        if subtotal_amt >= 100.0:
            return subtotal_amt * 0.10
        return 0.0


def main():
    while True:
        while True:
            order_id = input("Customer / Order ID: ").strip()
            if order_id:
                break
            print("Enter the customer or order ID.")

        customer_choice = input("Customer type (VIP/Standard) [VIP]: ").strip().lower()
        if customer_choice == "standard":
            order = TailoringOrder(order_id)
        else:
            order = VIPTailoringOrder(order_id)

        while True:
            service = input("Service name or STOP: ").strip()
            if service.upper() == "STOP":
                break
            if service == "":
                print("Enter the tailoring service name.")
                continue

            price_text = input("Price (AED): ").strip()
            try:
                order.add_item(service, price_text)
            except ValueError as err:
                print(err)
                continue

            added = order.items[-1]
            print(
                f"Added '{added['service']}' at AED {added['price']:.2f} "
                f"(Items in order: {len(order.items)})."
            )

        if not order.items:
            print("No tailoring services added. Please add at least one item to generate a bill.")
        else:
            print("\n" + "=" * 50)
            print(order.display_receipt())
            print("=" * 50)

        if input("Start another order? yes/no: ").strip().lower() != "yes":
            break


main()
