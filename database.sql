-- ============================================================================
-- SalesCRM - Customer Relationship and Sales Lead Management System
-- Database: crm_db (MySQL 8, InnoDB)
-- Run:  mysql -u root -p < database.sql
--       (or: mysql -u root -p -e "source database.sql")
-- 5 tables: companies, contacts, leads, activities, opportunities.
-- No user login or security tables: the demo login is client-side only.
-- ============================================================================

CREATE DATABASE IF NOT EXISTS crm_db
    CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE crm_db;

-- ----------------------------------------------------------------------------
-- company
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS companies (
    company_id   BIGINT       NOT NULL AUTO_INCREMENT,
    company_name VARCHAR(100) NOT NULL,
    industry     VARCHAR(50)  NOT NULL,
    website      VARCHAR(100) NULL,
    city         VARCHAR(50)  NOT NULL,
    phone        VARCHAR(15)  NOT NULL,
    status       VARCHAR(20)  NOT NULL DEFAULT 'ACTIVE',
    PRIMARY KEY (company_id),
    UNIQUE KEY uk_company_name (company_name),
    UNIQUE KEY uk_company_website (website),
    UNIQUE KEY uk_company_phone (phone),
    CHECK (status IN ('ACTIVE', 'INACTIVE'))
) ENGINE = InnoDB;

-- ----------------------------------------------------------------------------
-- contact (Company 1--N Contact)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS contacts (
    contact_id  BIGINT       NOT NULL AUTO_INCREMENT,
    company_id  BIGINT       NOT NULL,
    first_name  VARCHAR(50)  NOT NULL,
    last_name   VARCHAR(50)  NOT NULL,
    designation VARCHAR(100) NULL,
    email       VARCHAR(100) NOT NULL,
    phone       VARCHAR(15)  NOT NULL,
    PRIMARY KEY (contact_id),
    UNIQUE KEY uk_contact_email (email),
    UNIQUE KEY uk_contact_phone (phone),
    CONSTRAINT fk_contact_company FOREIGN KEY (company_id)
        REFERENCES companies (company_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE = InnoDB;

-- ----------------------------------------------------------------------------
-- lead (Company 1--N Lead, Contact 1--N Lead, optional)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS leads (
    lead_id      BIGINT       NOT NULL AUTO_INCREMENT,
    lead_source  VARCHAR(50)  NOT NULL,
    company_id   BIGINT       NOT NULL,
    contact_id   BIGINT       NULL,
    assigned_to  VARCHAR(100) NOT NULL,
    created_date DATE         NOT NULL,
    status       VARCHAR(20)  NOT NULL DEFAULT 'NEW',
    rating       VARCHAR(20)  NULL,
    notes        VARCHAR(500) NULL,
    PRIMARY KEY (lead_id),
    CHECK (status IN ('NEW', 'CONTACTED', 'QUALIFIED', 'CONVERTED', 'LOST')),
    CHECK (rating IN ('HOT', 'WARM', 'COLD')),
    CONSTRAINT fk_lead_company FOREIGN KEY (company_id)
        REFERENCES companies (company_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_lead_contact FOREIGN KEY (contact_id)
        REFERENCES contacts (contact_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE = InnoDB;

-- ----------------------------------------------------------------------------
-- activity (Lead 1--N Activity)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS activities (
    activity_id    BIGINT       NOT NULL AUTO_INCREMENT,
    lead_id        BIGINT       NOT NULL,
    activity_type  VARCHAR(20)  NOT NULL,
    subject        VARCHAR(200) NOT NULL,
    due_date       DATE         NOT NULL,
    completed_date DATE         NULL,
    outcome        VARCHAR(500) NULL,
    notes          VARCHAR(500) NULL,
    PRIMARY KEY (activity_id),
    CHECK (activity_type IN ('CALL', 'MEETING', 'EMAIL', 'FOLLOW_UP', 'DEMO')),
    CONSTRAINT fk_activity_lead FOREIGN KEY (lead_id)
        REFERENCES leads (lead_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE = InnoDB;

-- ----------------------------------------------------------------------------
-- opportunity (Lead 1--N Opportunity)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS opportunities (
    opportunity_id      BIGINT         NOT NULL AUTO_INCREMENT,
    lead_id             BIGINT         NOT NULL,
    opportunity_name    VARCHAR(100)   NOT NULL,
    estimated_value     DECIMAL(12, 2) NOT NULL,
    expected_close_date DATE           NOT NULL,
    stage               VARCHAR(20)    NOT NULL DEFAULT 'PROSPECTING',
    probability         INT            NOT NULL,
    PRIMARY KEY (opportunity_id),
    CHECK (stage IN ('PROSPECTING', 'QUALIFICATION', 'PROPOSAL', 'NEGOTIATION', 'CLOSED_WON', 'CLOSED_LOST')),
    CHECK (estimated_value > 0),
    CHECK (probability BETWEEN 0 AND 100),
    CONSTRAINT fk_opportunity_lead FOREIGN KEY (lead_id)
        REFERENCES leads (lead_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE = InnoDB;

-- ============================================================================
-- Seed data (canonical sample data)
-- 5 companies (4 ACTIVE, 1 INACTIVE), 6 contacts,
-- 6 leads (2 NEW, 1 CONTACTED, 1 QUALIFIED, 1 CONVERTED, 1 LOST),
-- 5 activities (3 completed, 2 due), 5 opportunities
-- (open pipeline 1500000.00, Closed Won 900000.00, total 2400000.00).
-- ============================================================================

INSERT IGNORE INTO companies (company_id, company_name, industry, website, city, phone, status) VALUES
(1, 'TechVista Solutions', 'IT Services', 'www.techvista.in', 'Bengaluru', '9845011101', 'ACTIVE'),
(2, 'GreenLeaf Foods', 'Food Processing', 'www.greenleaf.in', 'Mysuru', '9845022202', 'ACTIVE'),
(3, 'UrbanNest Realty', 'Real Estate', 'www.urbannest.in', 'Bengaluru', '9845033303', 'ACTIVE'),
(4, 'MediCare Hospitals', 'Healthcare', 'www.medicare.in', 'Chennai', '9845044404', 'ACTIVE'),
(5, 'BrightEdu Academy', 'Education', 'www.brightedu.in', 'Hyderabad', '9845055505', 'INACTIVE');

INSERT IGNORE INTO contacts (contact_id, company_id, first_name, last_name, designation, email, phone) VALUES
(1, 1, 'Rahul', 'Sharma', 'Sales Head', 'rahul.sharma@techvista.in', '9845011102'),
(2, 1, 'Priya', 'Nair', 'Purchase Manager', 'priya.nair@techvista.in', '9845011103'),
(3, 2, 'Anil', 'Kumar', 'Operations Manager', 'anil.kumar@greenleaf.in', '9845022203'),
(4, 3, 'Sneha', 'Patel', 'Director', 'sneha.patel@urbannest.in', '9845033304'),
(5, 4, 'Vikram', 'Rao', 'Procurement Lead', 'vikram.rao@medicare.in', '9845044405'),
(6, 5, 'Kavya', 'Reddy', 'Admin Officer', 'kavya.reddy@brightedu.in', '9845055506');

INSERT IGNORE INTO leads (lead_id, lead_source, company_id, contact_id, assigned_to, created_date, status, rating, notes) VALUES
(1, 'Website', 1, 1, 'Arjun Mehta', '2026-11-03', 'NEW', 'HOT', 'Enquired about the enterprise CRM plan through the website.'),
(2, 'Referral', 2, 3, 'Divya Shetty', '2026-11-10', 'CONTACTED', 'WARM', 'Referred by an existing customer; needs a demo next week.'),
(3, 'Trade Show', 3, 4, 'Arjun Mehta', '2026-11-15', 'QUALIFIED', 'HOT', 'Met at the Bengaluru business expo; budget approved.'),
(4, 'Cold Call', 4, 5, 'Suresh Nair', '2026-11-20', 'CONVERTED', 'HOT', 'Converted to an opportunity after the product demo.'),
(5, 'Social Media', 5, 6, 'Divya Shetty', '2026-11-25', 'LOST', 'COLD', 'No response after three follow-ups; marked lost.'),
(6, 'Email Campaign', 1, 2, 'Suresh Nair', '2026-12-01', 'NEW', 'WARM', 'Downloaded the product brochure; awaiting first call.');

INSERT IGNORE INTO activities (activity_id, lead_id, activity_type, subject, due_date, completed_date, outcome, notes) VALUES
(1, 1, 'CALL', 'Introductory call with Rahul Sharma', '2026-11-05', '2026-11-05', 'Connected - interested, asked for pricing.', NULL),
(2, 2, 'MEETING', 'Product demo at GreenLeaf office', '2026-11-12', '2026-11-12', 'Demo completed - wants a quotation.', NULL),
(3, 3, 'CALL', 'Follow-up on budget approval', '2026-11-18', NULL, NULL, 'Call before 4 PM.'),
(4, 4, 'MEETING', 'Contract discussion with MediCare', '2026-11-25', '2026-11-25', 'Terms agreed - opportunity created.', NULL),
(5, 6, 'EMAIL', 'Send brochure and pricing sheet', '2026-12-03', NULL, NULL, 'Attach the enterprise plan sheet.');

INSERT IGNORE INTO opportunities (opportunity_id, lead_id, opportunity_name, estimated_value, expected_close_date, stage, probability) VALUES
(1, 3, 'UrbanNest CRM Rollout', 420000.00, '2027-01-15', 'PROPOSAL', 60),
(2, 4, 'MediCare Annual Licence', 650000.00, '2027-02-01', 'NEGOTIATION', 80),
(3, 2, 'GreenLeaf Starter Pack', 180000.00, '2027-01-31', 'QUALIFICATION', 40),
(4, 1, 'TechVista Enterprise Plan', 250000.00, '2027-02-15', 'PROSPECTING', 25),
(5, 4, 'MediCare Support Contract', 900000.00, '2026-12-20', 'CLOSED_WON', 100);
