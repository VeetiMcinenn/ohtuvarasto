"""Flask web interface for managing warehouses and their stock."""

import math
import os

from flask import Flask, flash, redirect, render_template, request, url_for

from .varasto import Varasto


def create_app():
    """Create the application and its in-memory warehouse collection."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or os.urandom(32)
    warehouses = []

    def positive_number(field, label):
        """Read and validate a positive, finite number from a form field."""
        try:
            number = float(request.form.get(field, ""))
        except (TypeError, ValueError):
            raise ValueError(f"{label} must be a number.") from None
        if not math.isfinite(number) or number <= 0:
            raise ValueError(f"{label} must be greater than zero.")
        return number

    @app.get("/")
    def index():
        return render_template("index.html", warehouses=warehouses)

    @app.post("/warehouses")
    def create_warehouse():
        name = request.form.get("name", "").strip()
        if not name:
            flash("Enter a name for the warehouse.", "error")
            return redirect(url_for("index"))

        try:
            capacity = positive_number("capacity", "Capacity")
        except ValueError as error:
            flash(str(error), "error")
            return redirect(url_for("index"))

        warehouses.append({
            "id": len(warehouses) + 1,
            "name": name,
            "stock": Varasto(capacity),
        })
        flash(f'Warehouse "{name}" created.', "success")
        return redirect(url_for("index"))

    def change_stock(warehouse_id, adding):
        warehouse = next(
            (item for item in warehouses if item["id"] == warehouse_id), None
        )
        if warehouse is None:
            flash("Warehouse not found.", "error")
            return redirect(url_for("index"))

        try:
            amount = positive_number("amount", "Amount")
        except ValueError as error:
            flash(str(error), "error")
            return redirect(url_for("index"))

        if adding:
            space = warehouse["stock"].paljonko_mahtuu()
            warehouse["stock"].lisaa_varastoon(amount)
            if amount > space:
                flash(f"Only {space:g} units fit; the warehouse is now full.", "error")
            else:
                flash(f"Added {amount:g} units to {warehouse['name']}.", "success")
        else:
            removed = warehouse["stock"].ota_varastosta(amount)
            if removed < amount:
                flash(f"Only {removed:g} units were available and removed.", "error")
            else:
                flash(f"Removed {removed:g} units from {warehouse['name']}.", "success")
        return redirect(url_for("index"))

    @app.post("/warehouses/<int:warehouse_id>/add")
    def add_stock(warehouse_id):
        return change_stock(warehouse_id, adding=True)

    @app.post("/warehouses/<int:warehouse_id>/take")
    def take_stock(warehouse_id):
        return change_stock(warehouse_id, adding=False)

    return app


app = create_app()
