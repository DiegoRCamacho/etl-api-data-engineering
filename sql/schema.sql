CREATE TABLE IF NOT EXISTS public.products (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    category TEXT NOT NULL,
    price NUMERIC(10,2) NOT NULL CHECK (price >= 0),
    rating NUMERIC(3,2) NOT NULL CHECK (rating BETWEEN 0 AND 5),
    stock INTEGER NOT NULL CHECK (stock >= 0)
);