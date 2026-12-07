# Smart Queue Management System

A digital token system for physical queues. Users scan a QR code, join the
queue from their browser (no app to install), and get a live estimate of
when it's their turn.

## The Problem

Queues are fair but frustrating: wasted time, no idea how long the wait
will be, and crowded waiting areas.

## Features

- Join a queue by scanning a QR code, with no app to install
- Priority with aging: urgent tickets go first, but waiting tickets
  gain priority over time, so nobody starves
- Soft-drop for reneging: disconnected users get a grace period and keep
  their place if they return in time
- Dynamic ETA: recalculated from real service times whenever the queue changes
- Live notification when it's your turn

## How It Works

1. The server opens a queue and shows a QR code.
2. The user scans it and joins; the server issues a token and an ETA.
3. The server keeps ordering the queue and updating ETAs.
4. The user is notified when their turn arrives.


## Tech Stack

- Backend: Python, Flask (Rest API)
- Frontend: HTML, CSS, Vanilla JavaScript (Fetch API)
- Database: Local JSON file storage (`queue_data.json`)
- External API: QRServer API (for dynamic QR code generation)


## Future Scope

- Multi-counter routing
- Deadlock-safe scaling for many simultaneous users
- Pre-allocation of the counter or resource before the user arrives
