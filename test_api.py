import requests
import json

BASE_URL = "http://localhost:8000/api"  # Change to your Railway URL

def test_complete_flow():
    print("🧪 Testing EventHive API...")
    
    # 1. Register organizer
    print("\n1. Registering organizer...")
    response = requests.post(f"{BASE_URL}/auth/register", json={
        "email": "test@organizer.com",
        "full_name": "Test Organizer", 
        "password": "password123",
        "role": "organizer"
    })
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print("✅ Organizer registered")
    
    # 2. Login
    print("\n2. Logging in...")
    response = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "organizer@eventhive.com",
        "password": "organizer123"
    })
    
    if response.status_code == 200:
        token = response.json()['access_token']
        print("✅ Login successful")
        
        # 3. Create event
        print("\n3. Creating event...")
        headers = {"Authorization": f"Bearer {token}"}
        event_data = {
            "title": "Tech Meetup 2024",
            "description": "Amazing tech event",
            "location": "San Francisco, CA",
            "start_date": "2024-12-25T10:00:00",
            "end_date": "2024-12-25T18:00:00", 
            "category_id": 4,
            "tickets": [{
                "name": "General",
                "price": 50.0,
                "max_quantity": 100
            }]
        }
        
        response = requests.post(f"{BASE_URL}/events/", json=event_data, headers=headers)
        if response.status_code == 200:
            event = response.json()
            event_id = event['id']
            ticket_id = event['tickets'][0]['id']
            print(f"✅ Event created with ID: {event_id}")
            
            # 4. Publish event
            print("\n4. Publishing event...")
            response = requests.put(f"{BASE_URL}/events/{event_id}/publish", headers=headers)
            if response.status_code == 200:
                print("✅ Event published")
                
                # 5. Register attendee
                print("\n5. Registering attendee...")
                response = requests.post(f"{BASE_URL}/auth/register", json={
                    "email": "attendee@test.com",
                    "full_name": "Test Attendee",
                    "password": "password123",
                    "role": "attendee"
                })
                
                # 6. Login as attendee
                response = requests.post(f"{BASE_URL}/auth/login", json={
                    "email": "attendee@test.com", 
                    "password": "password123"
                })
                
                if response.status_code == 200:
                    attendee_token = response.json()['access_token']
                    
                    # 7. Create booking
                    print("\n6. Creating booking...")
                    attendee_headers = {"Authorization": f"Bearer {attendee_token}"}
                    booking_data = {
                        "event_id": event_id,
                        "ticket_type_id": ticket_id,
                        "quantity": 2,
                        "attendee_name": "John Doe",
                        "attendee_email": "john@example.com"
                    }
                    
                    response = requests.post(f"{BASE_URL}/bookings/", json=booking_data, headers=attendee_headers)
                    if response.status_code == 200:
                        booking = response.json()
                        print(f"✅ Booking created: {booking['booking_id']}")
                        print(f"💰 Total amount: ${booking['total_amount']}")
                        
                        # 8. Get events
                        print("\n7. Getting events...")
                        response = requests.get(f"{BASE_URL}/events/")
                        if response.status_code == 200:
                            events = response.json()
                            print(f"✅ Found {len(events)} events")
                            
                            print("\n🎉 All tests passed! EventHive is working correctly!")
                            return True

    print("\n❌ Tests failed")
    return False

if __name__ == "__main__":
    test_complete_flow()