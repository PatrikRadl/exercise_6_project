from circles_intersection_draw import draw_data
from circles_stats import has_intersection

circle_1 = {"x": 0, "y": 0, "r": 5}
circle_2 = {"x": 6, "y": 0, "r": 5}

vysledek = has_intersection(circle_1, circle_2)

if vysledek["intersects"]:
    print("Kružnice se protínají.")
    print("Počet průsečíků je:", vysledek["intersections_count"])
else:
    print("Kružnice se neprotínají.")
    print("Počet průsečíků je:", vysledek["intersections_count"])

draw_data(circle_1, circle_2)