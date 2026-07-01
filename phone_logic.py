class PhoneLogic:

    def __init__(self):
        pass

    def check_usage(self, persons, phones, hands):

        results = []

        for person in persons:

            px1, py1, px2, py2 = person["bbox"]

            using_phone = False

            for phone in phones:

                fx1, fy1, fx2, fy2 = phone["bbox"]

                phone_x = (fx1 + fx2) // 2
                phone_y = (fy1 + fy2) // 2

                # Phone must belong to this person
                if not (px1 <= phone_x <= px2 and py1 <= phone_y <= py2):
                    continue

                # Check if any hand is close to phone
                for hand in hands:

                    for hx, hy in hand:

                        distance = ((phone_x - hx) ** 2 + (phone_y - hy) ** 2) ** 0.5

                        if distance < 80:
                            using_phone = True
                            break

                    if using_phone:
                        break

                if using_phone:
                    break

            results.append({
                "id": person.get("id", -1),
                "bbox": person["bbox"],
                "using_phone": using_phone
            })

        return results