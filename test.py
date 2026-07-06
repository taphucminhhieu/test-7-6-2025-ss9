from fastapi import FastAPI, status, HTTPException, Response, Request
from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

app = FastAPI()

tickets_db = [
    {"id": 1, "movie_name": "Doctor Strange 3", "room_code": "IMAX-01",
        "quantity": 2, "status": "confirmed", "created_at": "2026-07-01T19:00:00Z"},
    {"id": 2, "movie_name": "Avatar 3", "room_code": "PREMIUM-02",
        "quantity": 1, "status": "confirmed", "created_at": "2026-07-01T20:15:00Z"}
]


class create_tiket():
    movie_name: str
    room_code: str
    quantity: int
    status: str
    created_at: datetime


@app.get('GET/tickets')
def render(response: Response):
    response.status_code = status.HTTP_200_OK
    return {
        'data': tickets_db
    }


@app.post('POST/tickets')
def add_ticket(newData: create_tiket, response: Response):
    for item in tickets_db:
        if item['movie_name'] == '' or item['room_code'] == '' or item['quantity '] == '':
            response.status_code = status.HTTP_400_BAD_REQUEST
            return {
                'message': 'LỖi: Không được để trống'
            }

        if item['movie_name'] == newData.code:
            response.status_code = status.HTTP_400_BAD_REQUEST
            return {
                'message': 'Lỗi: Vé xem phim tại phòng chiếu này đã được đặt!'
            }

    max_id = 0
    for item in tickets_db:
        if item['id'] > max_id:
            max_id = item['id']

    new_id = max_id + 1

    new_ticket = {
        'id': new_id,
        'movie_name': newData.movie_name,
        'room_code': newData.room_code,
        'quantity': newData.quantity,
        'status': newData.status,
        'created_at': newData.created_at
    }
    tickets_db.append(new_ticket)
    response.status_code = status.HTTP_201_CREATED
    return {
        'message': 'HTTP 201 Created',
        'data': new_ticket
    }


@app.delete('DELETE/tickets/{ticket_id}')
def delete_tiket(ticket_id: int, response: Response):
    for item in tickets_db:
        if item['id'] == ticket_id:
            tickets_db.remove(item)
            return {
                'message': 'Huỷ vé xem phim thành công'
            }
    response.status_code = status.HTTP_404_NOT_FOUND
    return {
        'error': 'Not Found',
        'message': 'Lỗi : KHông tìm thấy mã vé yêu cầu!'
    }
