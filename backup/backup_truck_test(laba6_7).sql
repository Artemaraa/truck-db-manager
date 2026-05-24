--
-- PostgreSQL database dump
--

\restrict Q70Px5RoMpo8mtvTVadteWudZtQvhQZVqzIWlw45NPeQcPHk9EjCmQD8q2uDDF2

-- Dumped from database version 18.3
-- Dumped by pg_dump version 18.3

-- Started on 2026-05-24 15:13:18

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- TOC entry 873 (class 1247 OID 29896)
-- Name: invoice_status; Type: TYPE; Schema: public; Owner: postgres
--

CREATE TYPE public.invoice_status AS ENUM (
    'Оплачен',
    'Не оплачен',
    'Просрочен'
);


ALTER TYPE public.invoice_status OWNER TO postgres;

--
-- TOC entry 870 (class 1247 OID 29891)
-- Name: parking_type; Type: TYPE; Schema: public; Owner: postgres
--

CREATE TYPE public.parking_type AS ENUM (
    'Открытая',
    'Закрытая'
);


ALTER TYPE public.parking_type OWNER TO postgres;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 230 (class 1259 OID 29983)
-- Name: cargo; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.cargo (
    cargo_id integer NOT NULL,
    fk_order_id integer NOT NULL,
    name character varying(100),
    weight_kg integer,
    volume_m3 integer,
    CONSTRAINT cargo_volume_m3_check CHECK ((volume_m3 > 0)),
    CONSTRAINT cargo_weight_kg_check CHECK ((weight_kg > 0))
);


ALTER TABLE public.cargo OWNER TO postgres;

--
-- TOC entry 229 (class 1259 OID 29982)
-- Name: cargo_cargo_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.cargo_cargo_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.cargo_cargo_id_seq OWNER TO postgres;

--
-- TOC entry 5091 (class 0 OID 0)
-- Dependencies: 229
-- Name: cargo_cargo_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.cargo_cargo_id_seq OWNED BY public.cargo.cargo_id;


--
-- TOC entry 220 (class 1259 OID 29904)
-- Name: clients; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.clients (
    client_id integer NOT NULL,
    inn character varying(12),
    name character varying(100) NOT NULL,
    phone character varying(20) NOT NULL
);


ALTER TABLE public.clients OWNER TO postgres;

--
-- TOC entry 219 (class 1259 OID 29903)
-- Name: clients_client_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.clients_client_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.clients_client_id_seq OWNER TO postgres;

--
-- TOC entry 5092 (class 0 OID 0)
-- Dependencies: 219
-- Name: clients_client_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.clients_client_id_seq OWNED BY public.clients.client_id;


--
-- TOC entry 226 (class 1259 OID 29946)
-- Name: drivers; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.drivers (
    driver_id integer NOT NULL,
    fk_truck_id integer NOT NULL,
    license_number character varying(20) NOT NULL,
    full_name character varying(100) NOT NULL,
    phone character varying(20) NOT NULL
);


ALTER TABLE public.drivers OWNER TO postgres;

--
-- TOC entry 225 (class 1259 OID 29945)
-- Name: drivers_driver_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.drivers_driver_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.drivers_driver_id_seq OWNER TO postgres;

--
-- TOC entry 5093 (class 0 OID 0)
-- Dependencies: 225
-- Name: drivers_driver_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.drivers_driver_id_seq OWNED BY public.drivers.driver_id;


--
-- TOC entry 232 (class 1259 OID 29999)
-- Name: invoices; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.invoices (
    invoice_id integer NOT NULL,
    fk_order_id integer NOT NULL,
    amount integer,
    status public.invoice_status DEFAULT 'Не оплачен'::public.invoice_status,
    invoice_date date,
    CONSTRAINT invoices_amount_check CHECK ((amount > 0))
);


ALTER TABLE public.invoices OWNER TO postgres;

--
-- TOC entry 231 (class 1259 OID 29998)
-- Name: invoices_invoice_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.invoices_invoice_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.invoices_invoice_id_seq OWNER TO postgres;

--
-- TOC entry 5094 (class 0 OID 0)
-- Dependencies: 231
-- Name: invoices_invoice_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.invoices_invoice_id_seq OWNED BY public.invoices.invoice_id;


--
-- TOC entry 234 (class 1259 OID 30017)
-- Name: maintenance; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.maintenance (
    maintenance_id integer NOT NULL,
    fk_truck_id integer NOT NULL,
    maintenance_date date,
    description text,
    cost integer NOT NULL,
    CONSTRAINT maintenance_cost_check CHECK ((cost > 0))
);


ALTER TABLE public.maintenance OWNER TO postgres;

--
-- TOC entry 233 (class 1259 OID 30016)
-- Name: maintenance_maintenance_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.maintenance_maintenance_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.maintenance_maintenance_id_seq OWNER TO postgres;

--
-- TOC entry 5095 (class 0 OID 0)
-- Dependencies: 233
-- Name: maintenance_maintenance_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.maintenance_maintenance_id_seq OWNED BY public.maintenance.maintenance_id;


--
-- TOC entry 228 (class 1259 OID 29967)
-- Name: orders; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.orders (
    order_id integer NOT NULL,
    fk_client_id integer NOT NULL,
    weight_kg integer,
    order_date date,
    total_cost integer,
    CONSTRAINT orders_total_cost_check CHECK ((total_cost > 0)),
    CONSTRAINT orders_weight_kg_check CHECK ((weight_kg > 0))
);


ALTER TABLE public.orders OWNER TO postgres;

--
-- TOC entry 227 (class 1259 OID 29966)
-- Name: orders_order_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.orders_order_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.orders_order_id_seq OWNER TO postgres;

--
-- TOC entry 5096 (class 0 OID 0)
-- Dependencies: 227
-- Name: orders_order_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.orders_order_id_seq OWNED BY public.orders.order_id;


--
-- TOC entry 222 (class 1259 OID 29916)
-- Name: parking_places; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.parking_places (
    parking_id integer NOT NULL,
    address character varying(200) NOT NULL,
    capacity integer NOT NULL,
    type public.parking_type,
    CONSTRAINT parking_places_capacity_check CHECK ((capacity > 0))
);


ALTER TABLE public.parking_places OWNER TO postgres;

--
-- TOC entry 221 (class 1259 OID 29915)
-- Name: parking_places_parking_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.parking_places_parking_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.parking_places_parking_id_seq OWNER TO postgres;

--
-- TOC entry 5097 (class 0 OID 0)
-- Dependencies: 221
-- Name: parking_places_parking_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.parking_places_parking_id_seq OWNED BY public.parking_places.parking_id;


--
-- TOC entry 236 (class 1259 OID 30035)
-- Name: trips; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.trips (
    trip_id integer NOT NULL,
    fk_order_id integer NOT NULL,
    fk_truck_id integer NOT NULL,
    departure_date date,
    arrival_date date,
    mileage_km integer NOT NULL,
    route_number character varying(50),
    CONSTRAINT trips_check CHECK ((arrival_date >= departure_date)),
    CONSTRAINT trips_mileage_km_check CHECK ((mileage_km > 0))
);


ALTER TABLE public.trips OWNER TO postgres;

--
-- TOC entry 235 (class 1259 OID 30034)
-- Name: trips_trip_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.trips_trip_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.trips_trip_id_seq OWNER TO postgres;

--
-- TOC entry 5098 (class 0 OID 0)
-- Dependencies: 235
-- Name: trips_trip_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.trips_trip_id_seq OWNED BY public.trips.trip_id;


--
-- TOC entry 237 (class 1259 OID 30057)
-- Name: truck_parking; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.truck_parking (
    truck_id integer NOT NULL,
    parking_id integer NOT NULL,
    start_date date NOT NULL,
    end_date date,
    CONSTRAINT truck_parking_check CHECK (((end_date IS NULL) OR (end_date >= start_date)))
);


ALTER TABLE public.truck_parking OWNER TO postgres;

--
-- TOC entry 224 (class 1259 OID 29927)
-- Name: trucks; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.trucks (
    truck_id integer NOT NULL,
    fk_parking_id integer NOT NULL,
    license_plate character varying(15) NOT NULL,
    brand character varying(50),
    model character varying(50),
    capacity_kg integer NOT NULL,
    CONSTRAINT trucks_capacity_kg_check CHECK ((capacity_kg > 0))
);


ALTER TABLE public.trucks OWNER TO postgres;

--
-- TOC entry 223 (class 1259 OID 29926)
-- Name: trucks_truck_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.trucks_truck_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.trucks_truck_id_seq OWNER TO postgres;

--
-- TOC entry 5099 (class 0 OID 0)
-- Dependencies: 223
-- Name: trucks_truck_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.trucks_truck_id_seq OWNED BY public.trucks.truck_id;


--
-- TOC entry 4864 (class 2604 OID 29986)
-- Name: cargo cargo_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cargo ALTER COLUMN cargo_id SET DEFAULT nextval('public.cargo_cargo_id_seq'::regclass);


--
-- TOC entry 4859 (class 2604 OID 29907)
-- Name: clients client_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.clients ALTER COLUMN client_id SET DEFAULT nextval('public.clients_client_id_seq'::regclass);


--
-- TOC entry 4862 (class 2604 OID 29949)
-- Name: drivers driver_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.drivers ALTER COLUMN driver_id SET DEFAULT nextval('public.drivers_driver_id_seq'::regclass);


--
-- TOC entry 4865 (class 2604 OID 30002)
-- Name: invoices invoice_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoices ALTER COLUMN invoice_id SET DEFAULT nextval('public.invoices_invoice_id_seq'::regclass);


--
-- TOC entry 4867 (class 2604 OID 30020)
-- Name: maintenance maintenance_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.maintenance ALTER COLUMN maintenance_id SET DEFAULT nextval('public.maintenance_maintenance_id_seq'::regclass);


--
-- TOC entry 4863 (class 2604 OID 29970)
-- Name: orders order_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.orders ALTER COLUMN order_id SET DEFAULT nextval('public.orders_order_id_seq'::regclass);


--
-- TOC entry 4860 (class 2604 OID 29919)
-- Name: parking_places parking_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.parking_places ALTER COLUMN parking_id SET DEFAULT nextval('public.parking_places_parking_id_seq'::regclass);


--
-- TOC entry 4868 (class 2604 OID 30038)
-- Name: trips trip_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.trips ALTER COLUMN trip_id SET DEFAULT nextval('public.trips_trip_id_seq'::regclass);


--
-- TOC entry 4861 (class 2604 OID 29930)
-- Name: trucks truck_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.trucks ALTER COLUMN truck_id SET DEFAULT nextval('public.trucks_truck_id_seq'::regclass);


--
-- TOC entry 5078 (class 0 OID 29983)
-- Dependencies: 230
-- Data for Name: cargo; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.cargo (cargo_id, fk_order_id, name, weight_kg, volume_m3) FROM stdin;
11	6	Утеплитель	1000	8
12	6	Утеплитель	1000	8
15	8	Краска	750	1
16	8	Краска	750	1
17	9	Арматура	3000	2
18	9	Арматура	3000	2
19	10	Доски обрезные	2000	4
20	10	Доски обрезные	2000	4
6	3	Пиломатериалы	2	6
24	11	пиво	1	1
26	11	пив	1	1
27	11	пиво	1	1
\.


--
-- TOC entry 5068 (class 0 OID 29904)
-- Dependencies: 220
-- Data for Name: clients; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.clients (client_id, inn, name, phone) FROM stdin;
2	5024123457	ИП Иванов А.А.	+7-903-222-3344
3	7702123458	АО "СтройТранс"	+7-495-333-4455
4	7813123459	ООО "Мебель-Люкс"	+7-812-444-5566
5	1644123460	ИП Петрова Е.В.	+7-927-555-6677
6	7711123461	ООО "Продукты"	+7-495-666-7788
7	5025123462	ИП Сидоров	+7-903-777-8899
8	7814123463	ЗАО "Стекло"	+7-812-888-9900
9	7712123464	ООО "Металл"	+7-495-999-0011
10	5026123465	ИП Васильев	+7-903-000-1122
11	123456789012	артем	1234567
13	2	777	2
\.


--
-- TOC entry 5074 (class 0 OID 29946)
-- Dependencies: 226
-- Data for Name: drivers; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.drivers (driver_id, fk_truck_id, license_number, full_name, phone) FROM stdin;
1	1	77 01 123456	Иванов Иван Иванович	+7-916-111-2233
2	2	78 02 234567	Петров Петр Петрович	+7-925-222-3344
3	3	50 03 345678	Сидоров Сидор Сидорович	+7-926-333-4455
4	4	77 04 456789	Смирнов Алексей Алексеевич	+7-903-444-5566
5	5	78 05 567890	Кузнецов Дмитрий Дмитриевич	+7-915-555-6677
6	6	50 06 678901	Попов Андрей Андреевич	+7-916-666-7788
7	7	77 07 789012	Васильев Сергей Сергеевич	+7-925-777-8899
8	8	78 08 890123	Павлов Николай Николаевич	+7-903-888-9900
9	9	50 09 901234	Федоров Михаил Михайлович	+7-915-999-0011
10	10	77 10 012345	Морозов Владимир Владимирович	+7-926-000-1122
\.


--
-- TOC entry 5080 (class 0 OID 29999)
-- Dependencies: 232
-- Data for Name: invoices; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.invoices (invoice_id, fk_order_id, amount, status, invoice_date) FROM stdin;
3	3	22000	Не оплачен	2024-02-05
6	6	10000	Оплачен	2024-02-08
8	8	7500	Оплачен	2024-02-10
9	9	25000	Не оплачен	2024-02-11
10	10	18000	Оплачен	2024-02-12
\.


--
-- TOC entry 5082 (class 0 OID 30017)
-- Dependencies: 234
-- Data for Name: maintenance; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.maintenance (maintenance_id, fk_truck_id, maintenance_date, description, cost) FROM stdin;
1	1	2024-01-15	Замена масла, ТО-1	15000
2	2	2024-01-20	Плановое ТО	20000
3	3	2024-01-25	Замена тормозных колодок	8000
4	4	2024-02-01	Диагностика двигателя	5000
5	5	2024-02-05	Замена шин	25000
6	6	2024-02-10	Ремонт подвески	12000
7	7	2024-02-15	Замена масла	15000
8	8	2024-02-20	Плановое ТО	20000
9	9	2024-02-25	Замена фильтров	7000
10	10	2024-03-01	Ремонт электрооборудования	9000
\.


--
-- TOC entry 5076 (class 0 OID 29967)
-- Dependencies: 228
-- Data for Name: orders; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.orders (order_id, fk_client_id, weight_kg, order_date, total_cost) FROM stdin;
3	3	5000	2024-02-03	22000
6	6	2000	2024-02-06	10000
8	8	1500	2024-02-08	7500
9	9	6000	2024-02-09	25000
10	10	4000	2024-02-10	18000
11	2	5000	2026-01-01	1
15	11	777	2026-01-01	7
\.


--
-- TOC entry 5070 (class 0 OID 29916)
-- Dependencies: 222
-- Data for Name: parking_places; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.parking_places (parking_id, address, capacity, type) FROM stdin;
1	ул. Дорожная, д. 10	50	Открытая
2	пр. Транспортный, д. 5	20	Закрытая
3	территория База Складская, д. 1	100	Открытая
4	ул. Логистическая, д. 3	30	Открытая
5	шоссе Энтузиастов, д. 15	40	Открытая
6	пер. Грузовой, д. 7	25	Закрытая
7	ул. Промышленная, д. 20	80	Открытая
8	пр. Автомобилистов, д. 11	35	Открытая
9	ул. Транспортная, д. 8	45	Открытая
10	территория Логистический центр	200	Открытая
\.


--
-- TOC entry 5084 (class 0 OID 30035)
-- Dependencies: 236
-- Data for Name: trips; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.trips (trip_id, fk_order_id, fk_truck_id, departure_date, arrival_date, mileage_km, route_number) FROM stdin;
3	3	3	2024-02-04	2024-02-06	800	МСК-НН-10
6	6	6	2024-02-08	2024-02-09	120	МСК-РЯЗ-01
8	8	8	2024-02-11	2024-02-12	180	МСК-ТВР-02
9	9	9	2024-02-13	2024-02-15	950	МСК-КРД-09
10	10	10	2024-02-14	2024-02-16	1100	МСК-СОЧ-01
\.


--
-- TOC entry 5085 (class 0 OID 30057)
-- Dependencies: 237
-- Data for Name: truck_parking; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.truck_parking (truck_id, parking_id, start_date, end_date) FROM stdin;
1	1	2024-01-01	2024-01-31
1	2	2024-02-01	\N
2	3	2024-02-16	\N
3	3	2024-01-01	2024-03-01
4	1	2024-01-01	\N
5	4	2024-01-01	2024-02-01
5	5	2024-02-02	\N
7	3	2024-02-11	\N
9	4	2024-01-01	2024-03-01
9	5	2024-03-02	\N
10	5	2024-01-01	\N
7	2	2024-01-01	2024-02-10
8	3	2024-01-01	2025-01-01
3	5	2026-02-02	\N
\.


--
-- TOC entry 5072 (class 0 OID 29927)
-- Dependencies: 224
-- Data for Name: trucks; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.trucks (truck_id, fk_parking_id, license_plate, brand, model, capacity_kg) FROM stdin;
1	1	А123ВС	KAMAZ	65115	15000
2	2	В456СД	KAMAZ	5490	20000
3	3	С789ЕК	GAZ	3302	1500
4	1	К001ОР	MAZ	5440	20000
5	4	М002РМ	SCANIA	R450	22000
6	5	О003ТН	MAN	TGX	24000
7	2	Р004УХ	VOLVO	FH	25000
8	3	С005ХХ	DAF	XF	23000
9	4	Т006АА	IVECO	Stralis	21000
10	5	У007ВВ	RENAULT	T	19000
\.


--
-- TOC entry 5100 (class 0 OID 0)
-- Dependencies: 229
-- Name: cargo_cargo_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.cargo_cargo_id_seq', 28, true);


--
-- TOC entry 5101 (class 0 OID 0)
-- Dependencies: 219
-- Name: clients_client_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.clients_client_id_seq', 16, true);


--
-- TOC entry 5102 (class 0 OID 0)
-- Dependencies: 225
-- Name: drivers_driver_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.drivers_driver_id_seq', 10, true);


--
-- TOC entry 5103 (class 0 OID 0)
-- Dependencies: 231
-- Name: invoices_invoice_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.invoices_invoice_id_seq', 10, true);


--
-- TOC entry 5104 (class 0 OID 0)
-- Dependencies: 233
-- Name: maintenance_maintenance_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.maintenance_maintenance_id_seq', 10, true);


--
-- TOC entry 5105 (class 0 OID 0)
-- Dependencies: 227
-- Name: orders_order_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.orders_order_id_seq', 15, true);


--
-- TOC entry 5106 (class 0 OID 0)
-- Dependencies: 221
-- Name: parking_places_parking_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.parking_places_parking_id_seq', 10, true);


--
-- TOC entry 5107 (class 0 OID 0)
-- Dependencies: 235
-- Name: trips_trip_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.trips_trip_id_seq', 10, true);


--
-- TOC entry 5108 (class 0 OID 0)
-- Dependencies: 223
-- Name: trucks_truck_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.trucks_truck_id_seq', 10, true);


--
-- TOC entry 4899 (class 2606 OID 29992)
-- Name: cargo cargo_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cargo
    ADD CONSTRAINT cargo_pkey PRIMARY KEY (cargo_id);


--
-- TOC entry 4881 (class 2606 OID 29914)
-- Name: clients clients_inn_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.clients
    ADD CONSTRAINT clients_inn_key UNIQUE (inn);


--
-- TOC entry 4883 (class 2606 OID 29912)
-- Name: clients clients_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.clients
    ADD CONSTRAINT clients_pkey PRIMARY KEY (client_id);


--
-- TOC entry 4891 (class 2606 OID 29958)
-- Name: drivers drivers_fk_truck_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.drivers
    ADD CONSTRAINT drivers_fk_truck_id_key UNIQUE (fk_truck_id);


--
-- TOC entry 4893 (class 2606 OID 29960)
-- Name: drivers drivers_license_number_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.drivers
    ADD CONSTRAINT drivers_license_number_key UNIQUE (license_number);


--
-- TOC entry 4895 (class 2606 OID 29956)
-- Name: drivers drivers_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.drivers
    ADD CONSTRAINT drivers_pkey PRIMARY KEY (driver_id);


--
-- TOC entry 4901 (class 2606 OID 30010)
-- Name: invoices invoices_fk_order_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoices
    ADD CONSTRAINT invoices_fk_order_id_key UNIQUE (fk_order_id);


--
-- TOC entry 4903 (class 2606 OID 30008)
-- Name: invoices invoices_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoices
    ADD CONSTRAINT invoices_pkey PRIMARY KEY (invoice_id);


--
-- TOC entry 4905 (class 2606 OID 30028)
-- Name: maintenance maintenance_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.maintenance
    ADD CONSTRAINT maintenance_pkey PRIMARY KEY (maintenance_id);


--
-- TOC entry 4897 (class 2606 OID 29976)
-- Name: orders orders_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.orders
    ADD CONSTRAINT orders_pkey PRIMARY KEY (order_id);


--
-- TOC entry 4885 (class 2606 OID 29925)
-- Name: parking_places parking_places_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.parking_places
    ADD CONSTRAINT parking_places_pkey PRIMARY KEY (parking_id);


--
-- TOC entry 4907 (class 2606 OID 30046)
-- Name: trips trips_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.trips
    ADD CONSTRAINT trips_pkey PRIMARY KEY (trip_id);


--
-- TOC entry 4909 (class 2606 OID 30065)
-- Name: truck_parking truck_parking_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.truck_parking
    ADD CONSTRAINT truck_parking_pkey PRIMARY KEY (truck_id, parking_id, start_date);


--
-- TOC entry 4887 (class 2606 OID 29939)
-- Name: trucks trucks_license_plate_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.trucks
    ADD CONSTRAINT trucks_license_plate_key UNIQUE (license_plate);


--
-- TOC entry 4889 (class 2606 OID 29937)
-- Name: trucks trucks_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.trucks
    ADD CONSTRAINT trucks_pkey PRIMARY KEY (truck_id);


--
-- TOC entry 4913 (class 2606 OID 29993)
-- Name: cargo cargo_fk_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cargo
    ADD CONSTRAINT cargo_fk_order_id_fkey FOREIGN KEY (fk_order_id) REFERENCES public.orders(order_id) ON DELETE CASCADE;


--
-- TOC entry 4911 (class 2606 OID 29961)
-- Name: drivers drivers_fk_truck_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.drivers
    ADD CONSTRAINT drivers_fk_truck_id_fkey FOREIGN KEY (fk_truck_id) REFERENCES public.trucks(truck_id);


--
-- TOC entry 4914 (class 2606 OID 30011)
-- Name: invoices invoices_fk_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoices
    ADD CONSTRAINT invoices_fk_order_id_fkey FOREIGN KEY (fk_order_id) REFERENCES public.orders(order_id) ON DELETE CASCADE;


--
-- TOC entry 4915 (class 2606 OID 30029)
-- Name: maintenance maintenance_fk_truck_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.maintenance
    ADD CONSTRAINT maintenance_fk_truck_id_fkey FOREIGN KEY (fk_truck_id) REFERENCES public.trucks(truck_id) ON DELETE CASCADE;


--
-- TOC entry 4912 (class 2606 OID 29977)
-- Name: orders orders_fk_client_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.orders
    ADD CONSTRAINT orders_fk_client_id_fkey FOREIGN KEY (fk_client_id) REFERENCES public.clients(client_id) ON DELETE CASCADE;


--
-- TOC entry 4916 (class 2606 OID 30047)
-- Name: trips trips_fk_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.trips
    ADD CONSTRAINT trips_fk_order_id_fkey FOREIGN KEY (fk_order_id) REFERENCES public.orders(order_id) ON DELETE CASCADE;


--
-- TOC entry 4917 (class 2606 OID 30052)
-- Name: trips trips_fk_truck_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.trips
    ADD CONSTRAINT trips_fk_truck_id_fkey FOREIGN KEY (fk_truck_id) REFERENCES public.trucks(truck_id) ON DELETE CASCADE;


--
-- TOC entry 4918 (class 2606 OID 30071)
-- Name: truck_parking truck_parking_parking_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.truck_parking
    ADD CONSTRAINT truck_parking_parking_id_fkey FOREIGN KEY (parking_id) REFERENCES public.parking_places(parking_id) ON DELETE CASCADE;


--
-- TOC entry 4919 (class 2606 OID 30066)
-- Name: truck_parking truck_parking_truck_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.truck_parking
    ADD CONSTRAINT truck_parking_truck_id_fkey FOREIGN KEY (truck_id) REFERENCES public.trucks(truck_id) ON DELETE CASCADE;


--
-- TOC entry 4910 (class 2606 OID 29940)
-- Name: trucks trucks_fk_parking_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.trucks
    ADD CONSTRAINT trucks_fk_parking_id_fkey FOREIGN KEY (fk_parking_id) REFERENCES public.parking_places(parking_id);


-- Completed on 2026-05-24 15:13:18

--
-- PostgreSQL database dump complete
--

\unrestrict Q70Px5RoMpo8mtvTVadteWudZtQvhQZVqzIWlw45NPeQcPHk9EjCmQD8q2uDDF2

