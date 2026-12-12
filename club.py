from pyscript import document

# List of VB club members.
club_members = ["Virk Eknoor","Abuiza Kiehla","Maria Graciella","Gill Sargunn","Levine Abby","Gambol Lily","Castro Daphne","Cuevas Mikaela","Jarlego Zoe","Lal Dhia","Paredes Roux","Sekhon Ishmeen","Osea Eleanor","America Erin"]


def verify_candidate(event=None):
    # The first and last name inputs.
    first_name = document.getElementById("first-name").value.strip()
    last_name = document.getElementById("last-name").value.strip()

    # Combines the first and last names.
    candidate = f"{first_name} {last_name}".strip()

    # Check membership 
    member_checker = candidate.upper() in [
        member.upper() for member in club_members
    ]

    # Stores the messages for the two possible results.
    messages = {
        True: f"Congratulations {candidate}! "
              "You are now part of the VB club.",
        False: f"Sorry {candidate}, "
               "your name is not on the list."
    }

    document.getElementById("message").innerText = (
        messages[member_checker]
    )
