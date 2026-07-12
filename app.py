from flask import Flask, redirect, session, render_template, url_for, request
from database import (
    initialize_database,
    create_default_admin,
    get_admin_dashboard_data,
    insert_trek,
    get_all_treks,
    get_trek_by_id,
    update_trek,
    delete_trek,
    get_pending_staff,
    approve_staff,
    get_all_users,
    get_approved_staff,
    assign_staff_to_trek,
    get_staff_treks,
    update_trek_status,
    get_available_treks,
    has_existing_booking,
    create_booking,
    get_user_bookings,
    cancel_booking,
    get_user_booked_treks,
    get_available_slots,
    blacklist_user,
    unblacklist_user,
    get_all_bookings
)
from auth import register_routes

# App setup
app = Flask(__name__)

app.secret_key = "trekking_management_secret_key"

register_routes(app)


# Access guard
def check_admin_access():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session["role"] != "admin":
        return "Access Denied"

    return None


@app.route("/")
def home():
    return redirect(url_for("login"))


# Admin routes
# Dashboard
@app.route("/admin")
def admin_dashboard():

    response = check_admin_access()

    if response:
        return response

    dashboard = get_admin_dashboard_data()

    return render_template(
        "admin/dashboard.html",
        name=session["name"],
        total_treks=dashboard["total_treks"],
        total_users=dashboard["total_users"],
        total_staff=dashboard["total_staff"],
        total_bookings=dashboard["total_bookings"]
    )


# ==========================
# Add Trek
# ==========================

@app.route("/admin/add-trek", methods=["GET", "POST"])
def add_trek():

    response = check_admin_access()

    if response:
        return response

    if request.method == "POST":
        name = request.form["name"]
        location = request.form["location"]
        difficulty = request.form["difficulty"]
        duration = int(request.form["duration"])
        available_slots = int(request.form["available_slots"])
        start_date = request.form["start_date"]
        end_date = request.form["end_date"]

        insert_trek(
            name,
            location,
            difficulty,
            duration,
            available_slots,
            start_date,
            end_date
        )

        return redirect(url_for("view_treks"))

    return render_template("admin/add_trek.html")


#===========================
#Edit Treks
#===========================

@app.route("/admin/edit-trek/<int:trek_id>", methods=["GET", "POST"])
def edit_trek(trek_id):

    response = check_admin_access()

    if response:
        return response

    if request.method == "POST":

        name = request.form["name"]
        location = request.form["location"]
        difficulty = request.form["difficulty"]
        duration = int(request.form["duration"])
        available_slots = int(request.form["available_slots"])
        start_date = request.form["start_date"]
        end_date = request.form["end_date"]

        update_trek(
            trek_id,
            name,
            location,
            difficulty,
            duration,
            available_slots,
            start_date,
            end_date
        )

        return redirect(url_for("view_treks"))

    trek = get_trek_by_id(trek_id)

    return render_template(
        "admin/edit_trek.html",
        trek=trek
    )

@app.route("/admin/assign-staff/<int:trek_id>", methods=["GET", "POST"])
def assign_staff(trek_id):

    response = check_admin_access()

    if response:
        return response

    if request.method == "POST":

        staff_id = request.form["staff_id"]

        assign_staff_to_trek(
            staff_id,
            trek_id
        )

        return redirect(url_for("view_treks"))

    staff = get_approved_staff()

    return render_template(
        "admin/assign_staff.html",
        staff=staff,
        trek_id=trek_id
    )

#===========================
# Delete Trek
#===========================
@app.route("/admin/delete-trek/<int:trek_id>")
def delete_trek_route(trek_id):

    response = check_admin_access()

    if response:
        return response

    delete_trek(trek_id)

    return redirect(url_for("view_treks"))

# ========================
# View Treks
# ========================

@app.route("/admin/view-treks")
def view_treks():

    response = check_admin_access()

    if response:
        return response

    treks = get_all_treks()

    return render_template(
        "admin/view_treks.html",
        treks=treks
    )



# ==========================
# Pending Staff
# ==========================

@app.route("/admin/pending-staff")
def pending_staff():

    response = check_admin_access()

    if response:
        return response

    staff = get_pending_staff()

    return render_template(
        "admin/pending_staff.html",
        staff=staff
    )


# =======================
# Approval Route
# =======================
@app.route("/admin/approve-staff/<int:staff_id>")
def approve_staff_route(staff_id):

    response = check_admin_access()

    if response:
        return response

    approve_staff(staff_id)

    return redirect(url_for("pending_staff"))


# ==========================
# View Users
# ==========================

@app.route("/admin/users")
def view_users():

    response = check_admin_access()

    if response:
        return response

    users = get_all_users()

    return render_template(
        "admin/view_users.html",
        users=users
    )


# ==========================
# View All Bookings
# ==========================

@app.route("/admin/bookings")
def view_bookings():

    response = check_admin_access()

    if response:
        return response

    bookings = get_all_bookings()

    return render_template(
        "admin/view_bookings.html",
        bookings=bookings
    )


#=========================
# Blacklisting/Unblacklisting Users
#=========================

@app.route("/admin/blacklist-user/<int:user_id>")
def blacklist_user_route(user_id):

    response = check_admin_access()

    if response:
        return response

    blacklist_user(user_id)

    return redirect(url_for("view_users"))


@app.route("/admin/unblacklist-user/<int:user_id>")
def unblacklist_user_route(user_id):

    response = check_admin_access()

    if response:
        return response

    unblacklist_user(user_id)

    return redirect(url_for("view_users"))

# Staff routes
# Dashboard
@app.route("/staff")
def staff_dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session["role"] != "staff":
        return "Access Denied"

    treks = get_staff_treks(session["user_id"])

    return render_template(
        "staff/dashboard.html",
        name=session["name"],
        treks=treks
    )


@app.route("/staff/accept/<int:trek_id>")
def staff_accept_trek(trek_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session["role"] != "staff":
        return "Access Denied"

    update_trek_status(
        trek_id,
        "Assigned"
    )

    return redirect(url_for("staff_dashboard"))

@app.route("/staff/start/<int:trek_id>")
def staff_start_trek(trek_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session["role"] != "staff":
        return "Access Denied"

    update_trek_status(
        trek_id,
        "Started"
    )

    return redirect(url_for("staff_dashboard"))

@app.route("/staff/complete/<int:trek_id>")
def staff_complete_trek(trek_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session["role"] != "staff":
        return "Access Denied"

    update_trek_status(
        trek_id,
        "Completed"
    )

    return redirect(url_for("staff_dashboard"))



# User routes
# Dashboard
@app.route("/user")
def user_dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session["role"] != "user":
        return "Access Denied"

    treks = get_available_treks()
    booked_treks = get_user_booked_treks(session["user_id"])
    
    return render_template(
        "user/dashboard.html",
        name=session["name"],
        treks=treks,
        booked_treks=booked_treks
    )

# Booking routes
# Create booking
@app.route("/user/book/<int:trek_id>")
def book_trek(trek_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session["role"] != "user":
        return "Access Denied"
    
    if get_available_slots(trek_id) == 0:

        return render_template(
            "user/dashboard.html",
            name=session["name"],
            treks=get_available_treks(),
            booked_treks=get_user_booked_treks(session["user_id"]),
            error="No slots available for this trek."
        )

    if has_existing_booking(
        session["user_id"],
        trek_id
    ):
        return render_template(
    "user/dashboard.html",
    name=session["name"],
    treks=get_available_treks(),
    booked_treks=get_user_booked_treks(session["user_id"]),
    error="You have already booked this trek."
    )

    create_booking(
        session["user_id"],
        trek_id
    )

    return redirect(url_for("user_dashboard"))


@app.route("/user/bookings")
def my_bookings():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session["role"] != "user":
        return "Access Denied"

    bookings = get_user_bookings(session["user_id"])

    return render_template(
        "user/bookings.html",
        bookings=bookings
    )

#===================
# Cancel Booking
#====================
@app.route("/user/cancel-booking/<int:booking_id>")
def cancel_booking_route(booking_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session["role"] != "user":
        return "Access Denied"

    cancel_booking(
    booking_id,
    session["user_id"])

    return redirect(url_for("my_bookings"))

if __name__ == "__main__":
    initialize_database()
    create_default_admin()
    app.run(debug=True, use_reloader=False)
