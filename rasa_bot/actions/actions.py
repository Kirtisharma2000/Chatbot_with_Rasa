from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk import FormValidationAction
from typing import Any, Text, Dict
import requests


BASE_URL = "http://127.0.0.1:5000"

class ValidateAppointmentForm(FormValidationAction):

    def name(self) -> Text:
        return "validate_appointment_form"

    def validate_name(self, slot_value, dispatcher, tracker, domain):
        if not slot_value or len(slot_value) < 2:
            dispatcher.utter_message(text="Please enter a valid name.")
            return {"name": None}
        return {"name": slot_value}

    def validate_location(self, slot_value, dispatcher, tracker, domain):
        allowed_locations = ["Rolling Meadows", "Mt. Prospect ", "Hoffman Estates"]

        if slot_value.capitalize() not in allowed_locations:
            dispatcher.utter_message(text="Please select a valid location (Rolling Meadows, Mt. Prospect, hoffman Esatates).")
            return {"location": None}

        return {"location": slot_value.capitalize()}

    def validate_doctor(self, slot_value, dispatcher, tracker, domain):
        if not slot_value:
            dispatcher.utter_message(text="Please provide doctor name.")
            return {"doctor": None}
        return {"doctor": slot_value}

    def validate_date(self, slot_value, dispatcher, tracker, domain):
        if not slot_value:
            dispatcher.utter_message(text="Please provide appointment date.")
            return {"date": None}
        return {"date": slot_value}

class ActionGetDoctors(Action):

    def name(self):
        return "action_get_doctors"

    def run(self, dispatcher, tracker, domain):

        try:
            response = requests.get(f"{BASE_URL}/doctors")
            doctors = response.json()

            if not doctors:
                dispatcher.utter_message(text="No doctors available right now.")
                return []

            msg = "👩‍⚕️ Available Doctors:\n\n"
            for d in doctors:
                msg += f"• {d['name']} ({d['specialization']})\n"

            dispatcher.utter_message(text=msg)

        except Exception as e:
            print(e)
            dispatcher.utter_message(text="❌ Unable to fetch doctors from server.")

        return []

class ActionGetServices(Action):

    def name(self):
        return "action_get_services"

    def run(self, dispatcher, tracker, domain):

        try:
            response = requests.get(f"{BASE_URL}/services")
            services = response.json()

            if not services:
                dispatcher.utter_message(text="No services available.")
                return []

            msg = "🩺 Services Available:\n\n"
            for s in services:
                msg += f"• {s['name']}\n"

            dispatcher.utter_message(text=msg)

        except Exception as e:
            print(e)
            dispatcher.utter_message(text="❌ Unable to fetch services.")

        return []

SYMPTOM_MAP = {
    "fever": "General Provider",
    "cough": "General Provider",
    "cold": "General Provider",
    "flu": "General Provider",
    "rash": "PA-C",
    "injury": "Urgent Care Provider",
    "burn": "Urgent Care Provider"
}


class ActionSuggestDoctor(Action):

    def name(self):
        return "action_suggest_doctor"

    def run(self, dispatcher, tracker, domain):

        text = tracker.latest_message.get("text", "").lower()
        doctor = "General Provider"

        for key, value in SYMPTOM_MAP.items():
            if key in text:
                doctor = value

        dispatcher.utter_message(
            text=f"👨‍⚕️ Based on symptoms, you should visit a **{doctor}**."
        )

        return []

class ActionBookAppointment(Action):

    def name(self):
        return "action_book_appointment"

    def run(self, dispatcher, tracker, domain):

        name = tracker.get_slot("name")
        doctor = tracker.get_slot("doctor")
        location = tracker.get_slot("location")
        date = tracker.get_slot("date")

        payload = {
            "name": name,
            "doctor": doctor,
            "location": location,
            "date": date
        }

        try:
            response = requests.post(
                f"{BASE_URL}/book_appointment",
                json=payload
            )

            if response.status_code == 200:
                dispatcher.utter_message(
                    text=f"✅ Appointment Confirmed!\n\n"
                         f"👤 Name: {name}\n"
                         f"👨‍⚕️ Doctor: {doctor}\n"
                         f"📍 Location: {location}\n"
                         f"📅 Date: {date}"
                )
            else:
                dispatcher.utter_message(text="⚠️ Failed to book appointment.")

        except Exception as e:
            print(e)
            dispatcher.utter_message(text="❌ Server not reachable.")

        return []


class ActionInsuranceInfo(Action):

    def name(self):
        return "action_insurance_info"

    def run(self, dispatcher, tracker, domain):

        try:
            msg = (
                "🧾 Accepted Insurance:\n"
                "• Aetna\n"
                "• BCBS PPO\n"
                "• Cigna\n"
                "• United Health Care\n"
                "• Medicare\n"
                "• Medicaid"
            )

            dispatcher.utter_message(text=msg)

        except Exception as e:
            print(e)
            dispatcher.utter_message(text="Unable to fetch insurance info.")

        return []
    
class ActionManageAppointment(Action):

    def name(self):
        return "action_manage_appointment"

    def run(self, dispatcher, tracker, domain):

        action_type = tracker.get_slot("action")
        name = tracker.get_slot("name")
        doctor = tracker.get_slot("doctor")
        date = tracker.get_slot("date")
        location = tracker.get_slot("location")

        if action_type == "cancel":
            dispatcher.utter_message(
                text="Sure, I can help cancel your appointment ❌\n\n"
                     "Please provide:\n"
                     "• Name\n"
                     "• Doctor name\n"
                     "• Date of appointment\n"
                     "• Location\n\n"
                     "This will help me find and cancel your booking quickly."
            )

        elif action_type == "reschedule":
            dispatcher.utter_message(
                text="🔄 Let’s update your appointment.\n\n"
                     "Please tell me what you would like to change:\n"
                     "• 📅 Date (e.g., tomorrow, next Monday)\n"
                     "• 📍 Location (clinic)\n"
                     "• 👨‍⚕️ Doctor (optional)\n\n"
                     "You can type your preference or choose an option below.",
                buttons=[
                    {"title": "📅 Change Date", "payload": "/manage_appointment{\"action\":\"reschedule\"}"},
                    {"title": "📍 Change Location", "payload": "/manage_appointment{\"action\":\"reschedule\"}"},
                    {"title": "👨‍⚕️ Change Doctor", "payload": "/manage_appointment{\"action\":\"reschedule\"}"}
                ]
            )

        else:
            dispatcher.utter_message(
                text="I can help you manage your appointment 📅\n\nWhat would you like to do?",
                buttons=[
                    {"title": "Cancel Appointment", "payload": "/manage_appointment{\"action\":\"cancel\"}"},
                    {"title": "Reschedule Appointment", "payload": "/manage_appointment{\"action\":\"reschedule\"}"}
                ]
            )

        return []

class ActionStoreFeedback(Action):

    def name(self):
        return "action_store_feedback"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text="Thank you for your feedback!")
        return []