from fastapi import FastAPI, HTTPException, Header, Depends
from pydantic import BaseModel
from typing import Literal
from database import get_connection, create_table

app = FastAPI()


USERS = {
    "admin-token": {"username": "admin", "role": "admin"},
    "support-token": {"username": "support", "role": "support"},
    "customer-token": {"username": "customer", "role": "customer"},
}


def verify_token(token: str | None = Header(default=None)):
    if token is None:
        raise HTTPException(status_code=401, detail="Invalid or missing API token")

    user = USERS.get(token)

    if user is None:
        raise HTTPException(status_code=401, detail="Invalid or missing API token")

    return user


create_table()


def require_role(*allowed_roles: str):
    def role_checker(user: dict = Depends(verify_token)):
        if user["role"] not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail="You don't have permission to perform this action",
            )

        return user

    return role_checker


class TicketCreate(BaseModel):
    title: str
    description: str
    priority: str


class TicketUpdate(BaseModel):
    title: str
    description: str
    priority: str
    status: Literal["open", "in_progress", "pending", "resolved", "closed"]
    assigned_to: str | None = None


@app.get("/")
def home():
    return {"message": "Welcome to SupportDesk API!"}


@app.post(
    "/tickets", dependencies=[Depends(require_role("admin", "support", "customer"))]
)
def create_ticket(ticket: TicketCreate, user: dict = Depends(verify_token)):
    connection = get_connection()

    cursor = connection.execute(
        """
        INSERT INTO tickets (title, description, priority, owner)
        VALUES (?, ?, ?, ?)
        """,
        (ticket.title, ticket.description, ticket.priority, user["username"]),
    )

    ticket_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return {"message": "Ticket created successfully", "ticket_id": ticket_id}


@app.get(
    "/tickets", dependencies=[Depends(require_role("admin", "support", "customer"))]
)
def get_tickets(
    priority: str | None = None,
    status: str | None = None,
    search: str | None = None,
    user: dict = Depends(verify_token),
):
    connection = get_connection()

    query = "SELECT * FROM tickets WHERE 1=1"
    params = []

    if user["role"] == "customer":
        query += " AND owner = ?"
        params.append(user["username"])

    if priority:
        query += " AND priority = ?"
        params.append(priority)

    if status:
        query += " AND status = ?"
        params.append(status)

    if search:
        query += " AND (title LIKE ? OR description LIKE ?)"
        params.append(f"%{search}%")
        params.append(f"%{search}%")

    rows = connection.execute(query, params).fetchall()

    connection.close()

    return [dict(row) for row in rows]


@app.get(
    "/tickets/{ticket_id}",
    dependencies=[Depends(require_role("admin", "support", "customer"))],
)
def get_ticket(ticket_id: int, user: dict = Depends(verify_token)):
    connection = get_connection()

    ticket = connection.execute(
        "SELECT * FROM tickets WHERE id = ?", (ticket_id,)
    ).fetchone()

    connection.close()

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    if user["role"] == "customer" and ticket["owner"] != user["username"]:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return dict(ticket)


@app.put(
    "/tickets/{ticket_id}", dependencies=[Depends(require_role("admin", "support"))]
)
def update_ticket(
    ticket_id: int, ticket: TicketUpdate, user: dict = Depends(verify_token)
):
    connection = get_connection()

    existing_ticket = connection.execute(
        "SELECT * FROM tickets WHERE id = ?", (ticket_id,)
    ).fetchone()

    if existing_ticket is None:
        connection.close()
        raise HTTPException(status_code=404, detail="Ticket not found")

    cursor = connection.execute(
        """
        UPDATE tickets
        SET title = ?, description = ?, priority = ?, status = ?, assigned_to = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
        """,
        (
            ticket.title,
            ticket.description,
            ticket.priority,
            ticket.status,
            ticket.assigned_to,
            ticket_id,
        ),
    )

    connection.commit()
    connection.close()

    return {"message": "Ticket updated successfully"}


@app.delete(
    "/tickets/{ticket_id}", dependencies=[Depends(require_role("admin", "support"))]
)
def delete_ticket(ticket_id: int):
    connection = get_connection()

    cursor = connection.execute("DELETE FROM tickets WHERE id = ?", (ticket_id,))

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return {"message": "Ticket deleted successfully"}
