"""
Run this script to populate your hotel management system with sample data.
You can run this in Django shell: python manage.py shell
Then execute: exec(open('populate_data.py').read())
"""

from django.contrib.auth.models import User
from hotelapp.models import Hotel, Room, Booking  # Adjust import based on your app name
from decimal import Decimal
from datetime import datetime, timedelta

def create_sample_data():
    # Create a sample hotel
    hotel, created = Hotel.objects.get_or_create(
        name="Grand Paradise Hotel",
        defaults={
            'location': 'Nairobi, Kenya',
            'description': 'A luxurious hotel in the heart of Nairobi with world-class amenities and services.',
        }
    )
    
    if created:
        print(f"Created hotel: {hotel.name}")
    else:
        print(f"Hotel already exists: {hotel.name}")
    
    # Create sample rooms with different price ranges
    room_data = [
        # Budget rooms (1000-3000)
        {'room_number': '101', 'room_type': 'Single', 'capacity': 1, 'price': Decimal('1500.00')},
        {'room_number': '102', 'room_type': 'Single', 'capacity': 1, 'price': Decimal('1800.00')},
        {'room_number': '103', 'room_type': 'Single', 'capacity': 1, 'price': Decimal('2200.00')},
        {'room_number': '104', 'room_type': 'Double', 'capacity': 2, 'price': Decimal('2800.00')},
        {'room_number': '105', 'room_type': 'Double', 'capacity': 2, 'price': Decimal('2900.00')},
        
        # Mid-range rooms (3000-6000)
        {'room_number': '201', 'room_type': 'Double', 'capacity': 2, 'price': Decimal('3500.00')},
        {'room_number': '202', 'room_type': 'Double', 'capacity': 2, 'price': Decimal('3800.00')},
        {'room_number': '203', 'room_type': 'Deluxe', 'capacity': 3, 'price': Decimal('4200.00')},
        {'room_number': '204', 'room_type': 'Deluxe', 'capacity': 3, 'price': Decimal('4800.00')},
        {'room_number': '205', 'room_type': 'Deluxe', 'capacity': 4, 'price': Decimal('5500.00')},
        {'room_number': '206', 'room_type': 'Suite', 'capacity': 4, 'price': Decimal('5800.00')},
        
        # Luxury rooms (6000+)
        {'room_number': '301', 'room_type': 'Suite', 'capacity': 4, 'price': Decimal('6500.00')},
        {'room_number': '302', 'room_type': 'Suite', 'capacity': 6, 'price': Decimal('7200.00')},
        {'room_number': '303', 'room_type': 'Presidential Suite', 'capacity': 8, 'price': Decimal('8500.00')},
        {'room_number': '304', 'room_type': 'Presidential Suite', 'capacity': 8, 'price': Decimal('9200.00')},
        {'room_number': '305', 'room_type': 'Presidential Suite', 'capacity': 10, 'price': Decimal('12000.00')},
    ]
    
    created_rooms = 0
    for room_info in room_data:
        room, created = Room.objects.get_or_create(
            hotel=hotel,
            room_number=room_info['room_number'],
            defaults={
                'room_type': room_info['room_type'],
                'capacity': room_info['capacity'],
                'price': room_info['price'],
                'status': 'available'
            }
        )
        if created:
            created_rooms += 1
            print(f"Created room: {room.room_number} - {room.room_type} - ${room.price}/night")
    
    print(f"\nTotal rooms created: {created_rooms}")
    print(f"Total rooms in hotel: {Room.objects.filter(hotel=hotel).count()}")
    
    # Create a second hotel for variety
    hotel2, created = Hotel.objects.get_or_create(
        name="Business Center Hotel",
        defaults={
            'location': 'CBD, Nairobi',
            'description': 'Perfect for business travelers with modern amenities and conference facilities.',
        }
    )
    
    if created:
        print(f"\nCreated second hotel: {hotel2.name}")
        
        # Add some rooms to the second hotel
        business_rooms = [
            {'room_number': 'B101', 'room_type': 'Single', 'capacity': 1, 'price': Decimal('2000.00')},
            {'room_number': 'B102', 'room_type': 'Single', 'capacity': 1, 'price': Decimal('2200.00')},
            {'room_number': 'B201', 'room_type': 'Double', 'capacity': 2, 'price': Decimal('3200.00')},
            {'room_number': 'B202', 'room_type': 'Double', 'capacity': 2, 'price': Decimal('3500.00')},
            {'room_number': 'B301', 'room_type': 'Suite', 'capacity': 4, 'price': Decimal('5500.00')},
        ]
        
        for room_info in business_rooms:
            Room.objects.get_or_create(
                hotel=hotel2,
                room_number=room_info['room_number'],
                defaults={
                    'room_type': room_info['room_type'],
                    'capacity': room_info['capacity'],
                    'price': room_info['price'],
                    'status': 'available'
                }
            )
        
        print(f"Added {len(business_rooms)} rooms to {hotel2.name}")

def print_price_summary():
    """Print a summary of rooms by price range"""
    print("\n" + "="*50)
    print("ROOM PRICING SUMMARY")
    print("="*50)
    
    budget_rooms = Room.objects.filter(price__lt=3000)
    mid_range_rooms = Room.objects.filter(price__gte=3000, price__lt=6000)
    luxury_rooms = Room.objects.filter(price__gte=6000)
    
    print(f"Budget Rooms (Under $3000): {budget_rooms.count()} rooms")
    for room in budget_rooms.order_by('price'):
        print(f"  - {room.room_type} ({room.room_number}): ${room.price}/night")
    
    print(f"\nMid-Range Rooms ($3000-$6000): {mid_range_rooms.count()} rooms")
    for room in mid_range_rooms.order_by('price'):
        print(f"  - {room.room_type} ({room.room_number}): ${room.price}/night")
    
    print(f"\nLuxury Rooms ($6000+): {luxury_rooms.count()} rooms")
    for room in luxury_rooms.order_by('price'):
        print(f"  - {room.room_type} ({room.room_number}): ${room.price}/night")
    
    print(f"\nTotal Rooms: {Room.objects.count()}")
    print("="*50)

if __name__ == "__main__":
    print("Creating sample hotel data...")
    create_sample_data()
    print_price_summary()
    print("\nSample data creation completed!")