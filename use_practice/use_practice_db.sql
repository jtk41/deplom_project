--
-- PostgreSQL database dump
--
-- Dumped from database version 18.2
-- Dumped by pg_dump version 18.1

-- Started on 2026-05-05 14:32:27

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
-- TOC entry 220 (class 1259 OID 49909)
-- Name: achievements; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.achievements (
    id integer NOT NULL,
    name character varying(777),
    description character varying(777),
    requirement integer
);


ALTER TABLE public.achievements OWNER TO postgres;

--
-- TOC entry 231 (class 1259 OID 50093)
-- Name: achievements_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.achievements ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.achievements_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 244 (class 1259 OID 50274)
-- Name: lobby_configs; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.lobby_configs (
    id integer CONSTRAINT lobby_config_id_not_null NOT NULL,
    rule_pack_id integer,
    question_pack_id integer
);


ALTER TABLE public.lobby_configs OWNER TO postgres;

--
-- TOC entry 243 (class 1259 OID 50273)
-- Name: lobby_config_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.lobby_configs ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.lobby_config_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 229 (class 1259 OID 50051)
-- Name: lobby_results; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.lobby_results (
    id integer NOT NULL,
    lobby_id integer,
    finished_at timestamp with time zone,
    user_place integer,
    user_score numeric(10,2),
    ranking_id integer NOT NULL,
    user_id integer
);


ALTER TABLE public.lobby_results OWNER TO postgres;

--
-- TOC entry 232 (class 1259 OID 50094)
-- Name: lobby_results_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.lobby_results ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.lobby_results_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 228 (class 1259 OID 50038)
-- Name: lobby_types; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.lobby_types (
    id integer NOT NULL,
    name character varying(255),
    description text
);


ALTER TABLE public.lobby_types OWNER TO postgres;

--
-- TOC entry 233 (class 1259 OID 50095)
-- Name: lobby_types_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.lobby_types ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.lobby_types_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 227 (class 1259 OID 49980)
-- Name: lobbys; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.lobbys (
    id integer NOT NULL,
    user_id integer,
    lobby_name character varying(255),
    password character varying(255),
    lobby_type_id integer,
    lobby_config_id integer,
    created_at timestamp with time zone,
    started_at timestamp with time zone,
    status character varying(255)
);


ALTER TABLE public.lobbys OWNER TO postgres;

--
-- TOC entry 234 (class 1259 OID 50096)
-- Name: lobbys_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.lobbys ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.lobbys_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 224 (class 1259 OID 49950)
-- Name: question_lists; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.question_lists (
    id integer CONSTRAINT questions_list_id_not_null NOT NULL,
    question_id integer,
    question_pack_id integer
);


ALTER TABLE public.question_lists OWNER TO postgres;

--
-- TOC entry 235 (class 1259 OID 50097)
-- Name: question_lists_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.question_lists ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.question_lists_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 246 (class 1259 OID 50296)
-- Name: question_packs; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.question_packs (
    id integer NOT NULL,
    name text
);


ALTER TABLE public.question_packs OWNER TO postgres;

--
-- TOC entry 245 (class 1259 OID 50295)
-- Name: question_packs_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.question_packs ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.question_packs_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 226 (class 1259 OID 49967)
-- Name: questions; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.questions (
    id integer NOT NULL,
    text text,
    image text,
    correct_answer character varying(255),
    difficulty numeric(4,2),
    total_attempts integer,
    correct_attempts integer,
    correct_percentage numeric(5,2),
    question_number integer,
    question_theme text
);


ALTER TABLE public.questions OWNER TO postgres;

--
-- TOC entry 236 (class 1259 OID 50098)
-- Name: questions_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.questions ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.questions_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 230 (class 1259 OID 50057)
-- Name: rankings; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.rankings (
    id integer NOT NULL,
    score numeric(10,2),
    lobby_type integer,
    last_update timestamp with time zone,
    user_id integer
);


ALTER TABLE public.rankings OWNER TO postgres;

--
-- TOC entry 237 (class 1259 OID 50099)
-- Name: rankings_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.rankings ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.rankings_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 222 (class 1259 OID 49933)
-- Name: roles; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.roles (
    id integer NOT NULL,
    role_name character varying(255)
);


ALTER TABLE public.roles OWNER TO postgres;

--
-- TOC entry 238 (class 1259 OID 50101)
-- Name: roles_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.roles ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.roles_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 223 (class 1259 OID 49944)
-- Name: rule_lists; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.rule_lists (
    id integer CONSTRAINT rules_list_id_not_null NOT NULL,
    rule_id integer,
    rule_pack_id integer
);


ALTER TABLE public.rule_lists OWNER TO postgres;

--
-- TOC entry 239 (class 1259 OID 50103)
-- Name: rule_lists_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.rule_lists ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.rule_lists_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 248 (class 1259 OID 50315)
-- Name: rule_packs; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.rule_packs (
    id integer NOT NULL,
    name text
);


ALTER TABLE public.rule_packs OWNER TO postgres;

--
-- TOC entry 247 (class 1259 OID 50314)
-- Name: rule_packs_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.rule_packs ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.rule_packs_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 225 (class 1259 OID 49956)
-- Name: rules; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.rules (
    id integer NOT NULL,
    name character varying(255),
    time_to_answer_sec integer,
    time_to_game_min integer,
    difficulty_max numeric(4,2),
    difficulty_min numeric(4,2)
);


ALTER TABLE public.rules OWNER TO postgres;

--
-- TOC entry 240 (class 1259 OID 50104)
-- Name: rules_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.rules ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.rules_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 221 (class 1259 OID 49917)
-- Name: user_achievements; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.user_achievements (
    id integer NOT NULL,
    achievement_id integer,
    date_earned date,
    user_id integer
);


ALTER TABLE public.user_achievements OWNER TO postgres;

--
-- TOC entry 241 (class 1259 OID 50105)
-- Name: user_achievements_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.user_achievements ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.user_achievements_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 250 (class 1259 OID 50357)
-- Name: user_statistics; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.user_statistics (
    id integer NOT NULL,
    user_id integer,
    daily_tournament_wins integer,
    weekly_tournament_wins integer,
    monthly_tournament_wins integer,
    yearly_tournament_wins integer,
    best_place_daily integer,
    best_place_weekly integer,
    best_place_monthly integer,
    best_place_yearly integer,
    fastest_time_seconds integer,
    total_tournaments_played integer,
    total_top100_finishes integer,
    allowed_tournament_level integer DEFAULT 1
);


ALTER TABLE public.user_statistics OWNER TO postgres;

--
-- TOC entry 249 (class 1259 OID 50356)
-- Name: user_statistics_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.user_statistics ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.user_statistics_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 219 (class 1259 OID 49901)
-- Name: users; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.users (
    id integer NOT NULL,
    name character varying(50),
    surname character varying(255),
    father_name character varying(255),
    nickname character varying(50),
    email character varying(255),
    password character varying(255),
    role_id integer
);


ALTER TABLE public.users OWNER TO postgres;

--
-- TOC entry 242 (class 1259 OID 50106)
-- Name: users_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.users ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.users_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 5024 (class 0 OID 49909)
-- Dependencies: 220
-- Data for Name: achievements; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.achievements OVERRIDING SYSTEM VALUE VALUES (1, 'Между небом и землей, лишь он один достойный', 'Занять первое место в ежегодном турнире', 1);
INSERT INTO public.achievements OVERRIDING SYSTEM VALUE VALUES (2, 'Претендент на трон', 'Отобраться в ежегодный турнир', 1);
INSERT INTO public.achievements OVERRIDING SYSTEM VALUE VALUES (3, 'Знатная особа', 'Отобраться в ежемесячный турнир', 1);
INSERT INTO public.achievements OVERRIDING SYSTEM VALUE VALUES (4, 'Простолюдин', 'Отобраться в еженедельный турнир', 1);
INSERT INTO public.achievements OVERRIDING SYSTEM VALUE VALUES (5, 'Первый шаг', 'Принять участие в официальном турнире', 1);
INSERT INTO public.achievements OVERRIDING SYSTEM VALUE VALUES (6, 'Успеть за 60 секунд, но потерпеть поражение', 'Ответьте на все вопросы за 60 секунд', 60);
INSERT INTO public.achievements OVERRIDING SYSTEM VALUE VALUES (7, 'Успеть за 60 секунд', 'Ответьте на все вопросы за 60 секунд, при этом ответив на все вопросы правильно', 60);


--
-- TOC entry 5048 (class 0 OID 50274)
-- Dependencies: 244
-- Data for Name: lobby_configs; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- TOC entry 5033 (class 0 OID 50051)
-- Dependencies: 229
-- Data for Name: lobby_results; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- TOC entry 5032 (class 0 OID 50038)
-- Dependencies: 228
-- Data for Name: lobby_types; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.lobby_types OVERRIDING SYSTEM VALUE VALUES (5, 'Открытое лобби', 'пользовательское лобби');
INSERT INTO public.lobby_types OVERRIDING SYSTEM VALUE VALUES (1, 'Ежедневный турнир', 'Системное лобби, для проведение ежедневных турниров');
INSERT INTO public.lobby_types OVERRIDING SYSTEM VALUE VALUES (2, 'Еженедельный турнир', 'Системное лобби, для проведение еженедельных турниров');
INSERT INTO public.lobby_types OVERRIDING SYSTEM VALUE VALUES (3, 'Ежемесячный турнир', 'Системное лобби, для проведение ежемесячных турниров');
INSERT INTO public.lobby_types OVERRIDING SYSTEM VALUE VALUES (4, 'Ежегодный турнир', 'Системное лобби, для проведение ежегодных турниров');
INSERT INTO public.lobby_types OVERRIDING SYSTEM VALUE VALUES (6, 'Закрытое лобби', 'пользовательское лобби закрытое паролем');


--
-- TOC entry 5031 (class 0 OID 49980)
-- Dependencies: 227
-- Data for Name: lobbys; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- TOC entry 5028 (class 0 OID 49950)
-- Dependencies: 224
-- Data for Name: question_lists; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- TOC entry 5050 (class 0 OID 50296)
-- Dependencies: 246
-- Data for Name: question_packs; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- TOC entry 5030 (class 0 OID 49967)
-- Dependencies: 226
-- Data for Name: questions; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- TOC entry 5034 (class 0 OID 50057)
-- Dependencies: 230
-- Data for Name: rankings; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- TOC entry 5026 (class 0 OID 49933)
-- Dependencies: 222
-- Data for Name: roles; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.roles OVERRIDING SYSTEM VALUE VALUES (1, 'Администратор');
INSERT INTO public.roles OVERRIDING SYSTEM VALUE VALUES (2, 'Модератор');
INSERT INTO public.roles OVERRIDING SYSTEM VALUE VALUES (3, 'Авторизированный пользователь');


--
-- TOC entry 5027 (class 0 OID 49944)
-- Dependencies: 223
-- Data for Name: rule_lists; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- TOC entry 5052 (class 0 OID 50315)
-- Dependencies: 248
-- Data for Name: rule_packs; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- TOC entry 5029 (class 0 OID 49956)
-- Dependencies: 225
-- Data for Name: rules; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- TOC entry 5025 (class 0 OID 49917)
-- Dependencies: 221
-- Data for Name: user_achievements; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.user_achievements OVERRIDING SYSTEM VALUE VALUES (1, 1, '2026-12-30', 1);
INSERT INTO public.user_achievements OVERRIDING SYSTEM VALUE VALUES (2, 2, '2026-12-30', 1);
INSERT INTO public.user_achievements OVERRIDING SYSTEM VALUE VALUES (3, 3, '2026-12-30', 1);
INSERT INTO public.user_achievements OVERRIDING SYSTEM VALUE VALUES (4, 4, '2026-12-30', 1);


--
-- TOC entry 5054 (class 0 OID 50357)
-- Dependencies: 250
-- Data for Name: user_statistics; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- TOC entry 5023 (class 0 OID 49901)
-- Dependencies: 219
-- Data for Name: users; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.users OVERRIDING SYSTEM VALUE VALUES (1, NULL, NULL, NULL, NULL, NULL, NULL, NULL);


--
-- TOC entry 5060 (class 0 OID 0)
-- Dependencies: 231
-- Name: achievements_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.achievements_id_seq', 7, true);


--
-- TOC entry 5061 (class 0 OID 0)
-- Dependencies: 243
-- Name: lobby_config_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.lobby_config_id_seq', 1, false);


--
-- TOC entry 5062 (class 0 OID 0)
-- Dependencies: 232
-- Name: lobby_results_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.lobby_results_id_seq', 1, false);


--
-- TOC entry 5063 (class 0 OID 0)
-- Dependencies: 233
-- Name: lobby_types_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.lobby_types_id_seq', 6, true);


--
-- TOC entry 5064 (class 0 OID 0)
-- Dependencies: 234
-- Name: lobbys_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.lobbys_id_seq', 1, false);


--
-- TOC entry 5065 (class 0 OID 0)
-- Dependencies: 235
-- Name: question_lists_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.question_lists_id_seq', 1, false);


--
-- TOC entry 5066 (class 0 OID 0)
-- Dependencies: 245
-- Name: question_packs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.question_packs_id_seq', 1, false);


--
-- TOC entry 5067 (class 0 OID 0)
-- Dependencies: 236
-- Name: questions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.questions_id_seq', 1, false);


--
-- TOC entry 5068 (class 0 OID 0)
-- Dependencies: 237
-- Name: rankings_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.rankings_id_seq', 1, false);


--
-- TOC entry 5069 (class 0 OID 0)
-- Dependencies: 238
-- Name: roles_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.roles_id_seq', 1, false);


--
-- TOC entry 5070 (class 0 OID 0)
-- Dependencies: 239
-- Name: rule_lists_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.rule_lists_id_seq', 1, false);


--
-- TOC entry 5071 (class 0 OID 0)
-- Dependencies: 247
-- Name: rule_packs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.rule_packs_id_seq', 1, false);


--
-- TOC entry 5072 (class 0 OID 0)
-- Dependencies: 240
-- Name: rules_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.rules_id_seq', 1, false);


--
-- TOC entry 5073 (class 0 OID 0)
-- Dependencies: 241
-- Name: user_achievements_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.user_achievements_id_seq', 4, true);


--
-- TOC entry 5074 (class 0 OID 0)
-- Dependencies: 249
-- Name: user_statistics_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.user_statistics_id_seq', 1, false);


--
-- TOC entry 5075 (class 0 OID 0)
-- Dependencies: 242
-- Name: users_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.users_id_seq', 1, true);


--
-- TOC entry 4834 (class 2606 OID 49916)
-- Name: achievements achievements_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.achievements
    ADD CONSTRAINT achievements_pkey PRIMARY KEY (id);


--
-- TOC entry 4856 (class 2606 OID 50279)
-- Name: lobby_configs lobby_config_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lobby_configs
    ADD CONSTRAINT lobby_config_pkey PRIMARY KEY (id);


--
-- TOC entry 4852 (class 2606 OID 50056)
-- Name: lobby_results lobby_results_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lobby_results
    ADD CONSTRAINT lobby_results_pkey PRIMARY KEY (id);


--
-- TOC entry 4850 (class 2606 OID 50045)
-- Name: lobby_types lobby_types_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lobby_types
    ADD CONSTRAINT lobby_types_pkey PRIMARY KEY (id);


--
-- TOC entry 4848 (class 2606 OID 49987)
-- Name: lobbys lobbys_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lobbys
    ADD CONSTRAINT lobbys_pkey PRIMARY KEY (id);


--
-- TOC entry 4858 (class 2606 OID 50303)
-- Name: question_packs question_packs_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.question_packs
    ADD CONSTRAINT question_packs_pkey PRIMARY KEY (id);


--
-- TOC entry 4842 (class 2606 OID 49955)
-- Name: question_lists questions_list_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.question_lists
    ADD CONSTRAINT questions_list_pkey PRIMARY KEY (id);


--
-- TOC entry 4846 (class 2606 OID 49974)
-- Name: questions questions_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.questions
    ADD CONSTRAINT questions_pkey PRIMARY KEY (id);


--
-- TOC entry 4854 (class 2606 OID 50062)
-- Name: rankings rankings_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.rankings
    ADD CONSTRAINT rankings_pkey PRIMARY KEY (id);


--
-- TOC entry 4838 (class 2606 OID 49938)
-- Name: roles roles_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.roles
    ADD CONSTRAINT roles_pkey PRIMARY KEY (id);


--
-- TOC entry 4860 (class 2606 OID 50322)
-- Name: rule_packs rule_packs_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.rule_packs
    ADD CONSTRAINT rule_packs_pkey PRIMARY KEY (id);


--
-- TOC entry 4840 (class 2606 OID 49949)
-- Name: rule_lists rules_list_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.rule_lists
    ADD CONSTRAINT rules_list_pkey PRIMARY KEY (id);


--
-- TOC entry 4844 (class 2606 OID 49961)
-- Name: rules rules_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.rules
    ADD CONSTRAINT rules_pkey PRIMARY KEY (id);


--
-- TOC entry 4836 (class 2606 OID 49922)
-- Name: user_achievements user_achievements_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.user_achievements
    ADD CONSTRAINT user_achievements_pkey PRIMARY KEY (id);


--
-- TOC entry 4832 (class 2606 OID 49908)
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- TOC entry 4873 (class 2606 OID 50309)
-- Name: lobby_configs lobby_configs_question_pack_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lobby_configs
    ADD CONSTRAINT lobby_configs_question_pack_id_fkey FOREIGN KEY (question_pack_id) REFERENCES public.question_packs(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4874 (class 2606 OID 50328)
-- Name: lobby_configs lobby_configs_rule_pack_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lobby_configs
    ADD CONSTRAINT lobby_configs_rule_pack_id_fkey FOREIGN KEY (rule_pack_id) REFERENCES public.rule_packs(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4871 (class 2606 OID 50088)
-- Name: lobby_results lobby_results_lobby_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lobby_results
    ADD CONSTRAINT lobby_results_lobby_id_fkey FOREIGN KEY (lobby_id) REFERENCES public.lobbys(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4872 (class 2606 OID 50339)
-- Name: lobby_results lobby_results_ranking_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lobby_results
    ADD CONSTRAINT lobby_results_ranking_id_fkey FOREIGN KEY (ranking_id) REFERENCES public.rankings(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4868 (class 2606 OID 50290)
-- Name: lobbys lobbys_lobby_config_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lobbys
    ADD CONSTRAINT lobbys_lobby_config_id_fkey FOREIGN KEY (lobby_config_id) REFERENCES public.lobby_configs(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4869 (class 2606 OID 50122)
-- Name: lobbys lobbys_lobby_type_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lobbys
    ADD CONSTRAINT lobbys_lobby_type_id_fkey FOREIGN KEY (lobby_type_id) REFERENCES public.lobby_types(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4870 (class 2606 OID 50107)
-- Name: lobbys lobbys_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lobbys
    ADD CONSTRAINT lobbys_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4866 (class 2606 OID 50127)
-- Name: question_lists question_lists_question_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.question_lists
    ADD CONSTRAINT question_lists_question_id_fkey FOREIGN KEY (question_id) REFERENCES public.questions(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4867 (class 2606 OID 50304)
-- Name: question_lists question_lists_question_pack_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.question_lists
    ADD CONSTRAINT question_lists_question_pack_id_fkey FOREIGN KEY (question_pack_id) REFERENCES public.question_packs(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4864 (class 2606 OID 50142)
-- Name: rule_lists rule_lists_rule_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.rule_lists
    ADD CONSTRAINT rule_lists_rule_id_fkey FOREIGN KEY (rule_id) REFERENCES public.rules(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4865 (class 2606 OID 50323)
-- Name: rule_lists rule_lists_rule_pack_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.rule_lists
    ADD CONSTRAINT rule_lists_rule_pack_id_fkey FOREIGN KEY (rule_pack_id) REFERENCES public.rule_packs(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4862 (class 2606 OID 50195)
-- Name: user_achievements user_achievements_achievements_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.user_achievements
    ADD CONSTRAINT user_achievements_achievements_id_fkey FOREIGN KEY (achievement_id) REFERENCES public.achievements(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4863 (class 2606 OID 50351)
-- Name: user_achievements user_achievements_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.user_achievements
    ADD CONSTRAINT user_achievements_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


--
-- TOC entry 4875 (class 2606 OID 50361)
-- Name: user_statistics user_statistics_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.user_statistics
    ADD CONSTRAINT user_statistics_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- TOC entry 4861 (class 2606 OID 50167)
-- Name: users users_roles_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_roles_id_fkey FOREIGN KEY (role_id) REFERENCES public.roles(id) ON UPDATE CASCADE ON DELETE CASCADE NOT VALID;


-- Completed on 2026-05-05 14:32:28

--
-- PostgreSQL database dump complete
--
