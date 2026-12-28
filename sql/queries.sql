-- 1. Count all tickets
SELECT COUNT(*) AS total_tickets
FROM tickets AS t;

-- 2. Find urgent tickets
SELECT *
FROM tickets AS t
WHERE t.priority = 'urgent';

-- 3. Find tickets with customer information
SELECT
    t.id,
    t.title,
    t.priority,
    c.username,
    c.email
FROM tickets AS t
JOIN customers AS c
    ON t.owner = c.username;

-- 4. Find customers without tickets
SELECT
    c.id,
    c.username,
    c.email
FROM customers AS c
LEFT JOIN tickets AS t
    ON c.username = t.owner
WHERE t.id IS NULL;

-- 5. Count tickets per customer
SELECT
    c.username,
    COUNT(t.id) AS ticket_count
FROM customers AS c
LEFT JOIN tickets AS t
    ON c.username = t.owner
GROUP BY c.username
ORDER BY ticket_count DESC;

-- 6. Find tickets without comments
SELECT
    t.id,
    t.title,
    t.priority
FROM tickets AS t
LEFT JOIN ticket_comments AS tc
    ON t.id = tc.ticket_id
WHERE tc.id IS NULL;

-- 7. View ticket comment history
SELECT
    t.id,
    t.title,
    tc.author,
    tc.message,
    tc.created_at
FROM tickets AS t
JOIN ticket_comments AS tc
    ON t.id = tc.ticket_id
ORDER BY t.id, tc.created_at;

-- 8. Count changes per ticket
SELECT
    h.ticket_id,
    t.title,
    COUNT(h.id) AS changes_count
FROM ticket_history AS h
JOIN tickets AS t
    ON h.ticket_id = t.id
GROUP BY h.ticket_id, t.title
ORDER BY changes_count DESC;

-- 9. Find the last update of each ticket
SELECT
    h.ticket_id,
    t.title,
    MAX(h.changed_at) AS last_updated
FROM ticket_history AS h
JOIN tickets AS t
    ON h.ticket_id = t.id
GROUP BY h.ticket_id, t.title
ORDER BY last_updated DESC;