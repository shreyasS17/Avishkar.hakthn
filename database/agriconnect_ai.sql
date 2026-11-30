--
-- PostgreSQL database dump
--

\restrict XbXKLBO0eayThF4dIydRdbm04zJVBtTs8D8kkgqKPnZgFnkIjGtN8XkTncLnod5

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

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

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: crops; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.crops (
    crop_id uuid DEFAULT gen_random_uuid() NOT NULL,
    farm_id uuid NOT NULL,
    crop_name character varying(100) NOT NULL,
    crop_variety character varying(100),
    sowing_date date,
    expected_harvest_date date,
    crop_status character varying(50) DEFAULT 'GROWING'::character varying
);


ALTER TABLE public.crops OWNER TO postgres;

--
-- Name: farm_activities; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.farm_activities (
    activity_id uuid DEFAULT gen_random_uuid() NOT NULL,
    farm_id uuid NOT NULL,
    activity_type character varying(100),
    description text,
    activity_date date DEFAULT CURRENT_DATE,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.farm_activities OWNER TO postgres;

--
-- Name: farmers; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.farmers (
    farmer_id uuid DEFAULT gen_random_uuid() NOT NULL,
    user_id uuid NOT NULL,
    farm_name character varying(150),
    village character varying(100),
    district character varying(100),
    state character varying(100)
);


ALTER TABLE public.farmers OWNER TO postgres;

--
-- Name: farms; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.farms (
    farm_id uuid DEFAULT gen_random_uuid() NOT NULL,
    farmer_id uuid NOT NULL,
    farm_location character varying(200),
    land_area numeric(10,2),
    soil_type character varying(100),
    irrigation_type character varying(100)
);


ALTER TABLE public.farms OWNER TO postgres;

--
-- Name: market_prices; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.market_prices (
    price_id uuid DEFAULT gen_random_uuid() NOT NULL,
    crop_name character varying(100) NOT NULL,
    market_name character varying(150),
    district character varying(100),
    price_per_quintal numeric(10,2),
    recorded_date date DEFAULT CURRENT_DATE
);


ALTER TABLE public.market_prices OWNER TO postgres;

--
-- Name: notifications; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.notifications (
    notification_id uuid DEFAULT gen_random_uuid() NOT NULL,
    user_id uuid NOT NULL,
    title character varying(150) NOT NULL,
    message text NOT NULL,
    notification_type character varying(100),
    is_read boolean DEFAULT false,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.notifications OWNER TO postgres;

--
-- Name: recommendations; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.recommendations (
    recommendation_id uuid DEFAULT gen_random_uuid() NOT NULL,
    farm_id uuid NOT NULL,
    crop_id uuid,
    recommendation_type character varying(100),
    recommendation_text text NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.recommendations OWNER TO postgres;

--
-- Name: soil_data; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.soil_data (
    soil_id uuid DEFAULT gen_random_uuid() NOT NULL,
    farm_id uuid NOT NULL,
    nitrogen numeric(10,2),
    phosphorus numeric(10,2),
    potassium numeric(10,2),
    soil_ph numeric(4,2),
    soil_moisture numeric(5,2),
    recorded_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.soil_data OWNER TO postgres;

--
-- Name: users; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.users (
    user_id uuid DEFAULT gen_random_uuid() NOT NULL,
    full_name character varying(100) NOT NULL,
    email character varying(150) NOT NULL,
    phone character varying(15),
    role character varying(20) NOT NULL,
    created_at timestamp with time zone DEFAULT now(),
    CONSTRAINT users_role_check CHECK (((role)::text = ANY ((ARRAY['farmer'::character varying, 'buyer'::character varying, 'admin'::character varying])::text[])))
);


ALTER TABLE public.users OWNER TO postgres;

--
-- Name: weather_data; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.weather_data (
    weather_id uuid DEFAULT gen_random_uuid() NOT NULL,
    farm_id uuid NOT NULL,
    temperature numeric(5,2),
    humidity numeric(5,2),
    rainfall numeric(10,2),
    wind_speed numeric(5,2),
    recorded_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.weather_data OWNER TO postgres;

--
-- Data for Name: crops; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.crops (crop_id, farm_id, crop_name, crop_variety, sowing_date, expected_harvest_date, crop_status) FROM stdin;
c83882f2-daad-4ead-bcb4-f6fda30e8fee	e9f85c9b-afd1-427d-b5b3-cbb2ab6207d4	Rice	BPT 5204	2026-11-01	2027-03-01	GROWING
\.


--
-- Data for Name: farm_activities; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.farm_activities (activity_id, farm_id, activity_type, description, activity_date, created_at) FROM stdin;
86f72c83-fed4-4cf3-a015-b539f3abb3ed	e9f85c9b-afd1-427d-b5b3-cbb2ab6207d4	IRRIGATION	Water supplied to rice crop through drip irrigation.	2026-11-30	2026-11-30 14:53:26.242424
\.


--
-- Data for Name: farmers; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.farmers (farmer_id, user_id, farm_name, village, district, state) FROM stdin;
3a55e99f-d926-41be-a0ec-f19753f6ee0b	757c6828-88b4-4664-9e37-4e64ebe17249	Green Valley Farm	Holehonnur	Shivamogga	Karnataka
\.


--
-- Data for Name: farms; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.farms (farm_id, farmer_id, farm_location, land_area, soil_type, irrigation_type) FROM stdin;
e9f85c9b-afd1-427d-b5b3-cbb2ab6207d4	3a55e99f-d926-41be-a0ec-f19753f6ee0b	Holehonnur	5.50	Red Soil	Drip Irrigation
\.


--
-- Data for Name: market_prices; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.market_prices (price_id, crop_name, market_name, district, price_per_quintal, recorded_date) FROM stdin;
4dd0fcbc-a616-461b-bce9-e15e2a2cf2c1	Rice	Shivamogga APMC	Shivamogga	2800.00	2026-11-30
\.


--
-- Data for Name: notifications; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.notifications (notification_id, user_id, title, message, notification_type, is_read, created_at) FROM stdin;
d4d8c2d2-ab81-41cb-aa8f-5e201b96aca2	757c6828-88b4-4664-9e37-4e64ebe17249	Crop Irrigation Reminder	Please monitor soil moisture and check irrigation requirements for your rice crop.	REMINDER	f	2026-11-30 14:57:37.574498
\.


--
-- Data for Name: recommendations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.recommendations (recommendation_id, farm_id, crop_id, recommendation_type, recommendation_text, created_at) FROM stdin;
8d034ea0-bf5b-4ec1-a4fe-d4faa69feb80	e9f85c9b-afd1-427d-b5b3-cbb2ab6207d4	c83882f2-daad-4ead-bcb4-f6fda30e8fee	IRRIGATION	Monitor soil moisture regularly. Irrigate the rice crop when required.	2026-11-30 14:51:31.958704
\.


--
-- Data for Name: soil_data; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.soil_data (soil_id, farm_id, nitrogen, phosphorus, potassium, soil_ph, soil_moisture, recorded_at) FROM stdin;
8b534dbd-e854-4fe6-a82d-8bc883663f52	e9f85c9b-afd1-427d-b5b3-cbb2ab6207d4	120.00	45.00	180.00	6.50	35.00	2026-11-30 14:47:09.959302
\.


--
-- Data for Name: users; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.users (user_id, full_name, email, phone, role, created_at) FROM stdin;
757c6828-88b4-4664-9e37-4e64ebe17249	Test Farmer	testfarmer@gmail.com	\N	farmer	2026-11-30 14:37:53.360338+05:30
\.


--
-- Data for Name: weather_data; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.weather_data (weather_id, farm_id, temperature, humidity, rainfall, wind_speed, recorded_at) FROM stdin;
058c353c-f207-4eff-897f-e8842dd962fe	e9f85c9b-afd1-427d-b5b3-cbb2ab6207d4	28.50	72.00	12.50	8.00	2026-11-30 14:49:15.958335
\.


--
-- Name: crops crops_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.crops
    ADD CONSTRAINT crops_pkey PRIMARY KEY (crop_id);


--
-- Name: farm_activities farm_activities_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.farm_activities
    ADD CONSTRAINT farm_activities_pkey PRIMARY KEY (activity_id);


--
-- Name: farmers farmers_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.farmers
    ADD CONSTRAINT farmers_pkey PRIMARY KEY (farmer_id);


--
-- Name: farmers farmers_user_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.farmers
    ADD CONSTRAINT farmers_user_id_key UNIQUE (user_id);


--
-- Name: farms farms_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.farms
    ADD CONSTRAINT farms_pkey PRIMARY KEY (farm_id);


--
-- Name: market_prices market_prices_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.market_prices
    ADD CONSTRAINT market_prices_pkey PRIMARY KEY (price_id);


--
-- Name: notifications notifications_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.notifications
    ADD CONSTRAINT notifications_pkey PRIMARY KEY (notification_id);


--
-- Name: recommendations recommendations_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.recommendations
    ADD CONSTRAINT recommendations_pkey PRIMARY KEY (recommendation_id);


--
-- Name: soil_data soil_data_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.soil_data
    ADD CONSTRAINT soil_data_pkey PRIMARY KEY (soil_id);


--
-- Name: users users_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_email_key UNIQUE (email);


--
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (user_id);


--
-- Name: weather_data weather_data_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.weather_data
    ADD CONSTRAINT weather_data_pkey PRIMARY KEY (weather_id);


--
-- Name: crops crops_farm_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.crops
    ADD CONSTRAINT crops_farm_id_fkey FOREIGN KEY (farm_id) REFERENCES public.farms(farm_id);


--
-- Name: farm_activities farm_activities_farm_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.farm_activities
    ADD CONSTRAINT farm_activities_farm_id_fkey FOREIGN KEY (farm_id) REFERENCES public.farms(farm_id);


--
-- Name: farmers farmers_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.farmers
    ADD CONSTRAINT farmers_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(user_id);


--
-- Name: farms farms_farmer_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.farms
    ADD CONSTRAINT farms_farmer_id_fkey FOREIGN KEY (farmer_id) REFERENCES public.farmers(farmer_id);


--
-- Name: notifications notifications_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.notifications
    ADD CONSTRAINT notifications_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(user_id);


--
-- Name: recommendations recommendations_crop_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.recommendations
    ADD CONSTRAINT recommendations_crop_id_fkey FOREIGN KEY (crop_id) REFERENCES public.crops(crop_id);


--
-- Name: recommendations recommendations_farm_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.recommendations
    ADD CONSTRAINT recommendations_farm_id_fkey FOREIGN KEY (farm_id) REFERENCES public.farms(farm_id);


--
-- Name: soil_data soil_data_farm_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.soil_data
    ADD CONSTRAINT soil_data_farm_id_fkey FOREIGN KEY (farm_id) REFERENCES public.farms(farm_id);


--
-- Name: weather_data weather_data_farm_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.weather_data
    ADD CONSTRAINT weather_data_farm_id_fkey FOREIGN KEY (farm_id) REFERENCES public.farms(farm_id);


--
-- PostgreSQL database dump complete
--

\unrestrict XbXKLBO0eayThF4dIydRdbm04zJVBtTs8D8kkgqKPnZgFnkIjGtN8XkTncLnod5

