"""Hostel Room Allocator - allocate students to hostel rooms by capacity and floor.
Usage: python3 hostel_room_allocator.py demo
       python3 hostel_room_allocator.py
"""
import sys

def allocate(students, rooms):
    """students: list of names. rooms: list of (room_no, floor, capacity).
    Returns (allocations dict room->students, unallocated list)."""
    alloc = {r[0]: [] for r in rooms}
    queue = list(students)
    for room_no, floor, cap in rooms:
        while queue and len(alloc[room_no]) < cap:
            alloc[room_no].append(queue.pop(0))
    return alloc, queue

def demo():
    students = ["Aarav", "Priya", "Rohan", "Sneha", "Vikram", "Ananya", "Karan", "Meera", "Arjun"]
    rooms = [("101", 1, 3), ("102", 1, 3), ("201", 2, 2), ("202", 2, 2)]
    alloc, unalloc = allocate(students, rooms)
    print("=== Hostel Room Allocation (Demo) ===")
    total_cap = sum(r[2] for r in rooms)
    print(f"Students: {len(students)} | Total capacity: {total_cap} rooms: {len(rooms)}")
    for room_no, floor, cap in rooms:
        occupants = alloc[room_no]
        print(f"Room {room_no} (Floor {floor}, {len(occupants)}/{cap}): {', '.join(occupants) if occupants else 'Empty'}")
    occupied = sum(1 for v in alloc.values() if v)
    print(f"Occupancy: {occupied}/{len(rooms)} rooms used")
    print(f"Unallocated: {unalloc if unalloc else 'None - everyone housed'}")

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo(); return
    try:
        n = int(input("How many students? "))
        students = [input(f"Student {i+1}: ").strip() for i in range(n)]
        r = int(input("How many rooms? "))
        rooms = []
        for i in range(r):
            no = input(f"Room {i+1} number: ").strip()
            floor = int(input("Floor: ")); cap = int(input("Capacity: "))
            rooms.append((no, floor, cap))
    except ValueError:
        print("Please enter numbers only."); return
    alloc, unalloc = allocate(students, rooms)
    for room_no, floor, cap in rooms:
        print(f"Room {room_no}: {', '.join(alloc[room_no]) or 'Empty'}")
    if unalloc:
        print(f"Unallocated ({len(unalloc)}): {', '.join(unalloc)}")

if __name__ == "__main__":
    main()
