-- Keep a log of any SQL queries you execute as you solve the mystery.
 -- 1 Meeting the data
.schema -- Table
 -- columns
 -- bakery_security_logs

SELECT *
FROM bakery_security_logs
LIMIT 15;

-- Knowing the columns
 -- license_plate
 -- activity
 -- minute
 -- hour
 -- day
 -- month
 -- year
 -- id
 -- Checking total of lines

SELECT COUNT()
FROM bakery_security_logs
WHERE id > 0;

-- 468 records
 -- Checking for case of anomalies at column activity

SELECT DISTINCT activity
FROM bakery_security_logs;


SELECT COUNT(activity)
FROM bakery_security_logs
WHERE activity = 'entrance';

-- people

SELECT *
FROM people
LIMIT 15;

-- Knowing the columns
 -- lincence_plate
 -- passport_number
 -- phone_number
 -- name
 -- id
 -- OBERVATION columns phone_number, passport_number, lincence_plate contains NULL
 -- Checking total of lines

SELECT COUNT()
FROM people
WHERE id > 0;

-- 200 records
 -- phone_calls

SELECT *
FROM phone_calls
LIMIT 15;

-- Knowing the columns
 -- duration
 -- day
 -- month
 -- year
 -- receiver
 -- caller
 -- id
 -- Checking total of lines

SELECT COUNT()
FROM phone_calls
WHERE id > 0;

-- 518 records
 -- passengers

SELECT *
FROM passengers
LIMIT 15;

-- Knowing the columns
 -- seat
 -- passport_number
 -- flight_id
 -- Checking total of lines

SELECT COUNT()
FROM passengers
WHERE flight_id > 0;

-- 359 records
 -- flights

SELECT *
FROM flights
LIMIT 15;

-- Knowing the columns
 -- minute
 -- hour
 -- day
 -- month
 -- year
 -- destination_airport_id
 -- original_airport_id
 -- id
 -- Checking total of lines

SELECT COUNT()
FROM flights
WHERE id > 0;

-- 58 records
 -- airports

SELECT *
FROM airports
LIMIT 15;

-- Knowing the columns
 -- city
 -- full_name
 -- abbreviation
 -- id
 -- OBERVATION No need for checking total of lines with [SELECT COUNT() FROM airports WHERE id > 0;]
 -- 12 records
 -- bank_accounts

SELECT *
FROM bank_accounts
LIMIT 15;

-- Knowing the columns
 -- creation_year
 -- person_id
 -- account_number
 -- Checking total of lines

SELECT COUNT()
FROM bank_accounts
WHERE account_number > 0;

-- 137 records
 -- atm_transactions

SELECT *
FROM atm_transactions
LIMIT 15;

-- Knowing the columns
 -- amount
 -- transaction_type
 -- atm_location
 -- day
 -- month
 -- year
 -- account_number
 -- id
 -- Checking total of lines

SELECT COUNT()
FROM atm_transactions
WHERE id > 0;

-- 1332 records
 -- interviews

SELECT *
FROM interviews
LIMIT 15;

-- Knowing the columns
 -- transcript
 -- day
 -- month
 -- year
 -- name
 -- id
 -- Checking total of lines

SELECT COUNT()
FROM interviews
WHERE id > 0;

-- 192 records
 -- crime_scene_reports

SELECT *
FROM crime_scene_reports
LIMIT 15;

-- Knowing the columns
 -- description
 -- street
 -- day
 -- month
 -- year
 -- id
 -- Checking total of lines

SELECT COUNT()
FROM crime_scene_reports
WHERE id > 0;

-- 301 records
 -- Begin of trying to figure this duck out :

SELECT *
FROM crime_scene_reports
WHERE description LIKE "%duck%";

-- id;year;month;day;street;description key words
 -- 295;2025;7;28;Humprey Street; theft 10:15, 3 witnesses, interviews today, mentions bakery
 --

SELECT *
FROM interviews
WHERE transcript LIKE "%bakery%"
    AND DAY = 28;

-- id;name;year;month;day;trascript key words
 -- 161;Ruth;2025;7;28;within 10 minutes of theft, thief's car parking lot drive away, time frame
 -- 162;Eugene;2025;7;28;earlier this morning, thief at ATM leggett street, withdraw
 -- 163;Raymond;2025;7;28;thiefs called less than a minute, earliest flight of 29th, accomplice purchases flight tickets

SELECT *
FROM phone_calls
WHERE DAY = 28
    AND duration < 60;

-- and

SELECT *
FROM flights
WHERE DAY = 29
ORDER BY HOUR;


SELECT *
FROM atm_transactions
WHERE DAY = 28
    AND atm_location = "Leggett Street"
    AND transaction_type = "withdraw";


SELECT *
FROM bakery_security_logs
WHERE HOUR = 10
    AND MINUTE >= 15
    AND MINUTE <= 25
    AND activity = "exit";


SELECT *
FROM flights
WHERE id = 36;


SELECT *
FROM passengers
WHERE flight_id = 36;

-- Probably the thief is one of those people:

SELECT *
FROM people
WHERE passport_number IN
        (SELECT passport_number
         FROM passengers
         WHERE flight_id = 36);

-- and called one of those

SELECT *
FROM phone_calls
WHERE duration < 60
    AND caller IN
        (SELECT phone_number
         FROM people
         WHERE passport_number IN
                 (SELECT passport_number
                  FROM passengers
                  WHERE flight_id = 36));

-- OBSERVATION: number (499) 555-9472 was in the flight_36 and is a caller to (717) 555-1342
-- Keep following the trail
-- Name of people who receive call(s) from people who was at the earliest flight of July 29th:

SELECT *
FROM people
WHERE phone_number IN
        (SELECT receiver
         FROM phone_calls
         WHERE duration < 60
             AND caller IN
                 (SELECT phone_number
                  FROM people
                  WHERE passport_number IN
                          (SELECT passport_number
                           FROM passengers
                           WHERE flight_id = 36)));

-- OBSERVATION: Melissa receveid (717) 555-1342 call from Kelsey (499) 555-9472 who was in the flight_36.
-- OBSERVATION: Melissa id = 626361 ...

SELECT COUNT(person_id)
FROM bank_accounts
WHERE person_id = 626361;

-- does not own a bank account
 -- What about Kelsey ? ...

SELECT COUNT(person_id)
FROM bank_accounts
WHERE person_id = 560886;

-- does not own a bank account also
 -- Who was atthe ATM ?

SELECT *
FROM atm_transactions
WHERE DAY = 28
    AND atm_location = "Leggett Street"
    AND transaction_type = "withdraw";

-- What are the IDs for those accounts ?

SELECT *
FROM bank_accounts
WHERE account_number IN
        (SELECT account_number
         FROM atm_transactions
         WHERE DAY = 28
             AND atm_location = "Leggett Street"
             AND transaction_type = "withdraw");

-- Who owns those accounts ?

SELECT *
FROM people
WHERE id IN
        (SELECT person_id
         FROM bank_accounts
         WHERE account_number IN
                 (SELECT account_number
                  FROM atm_transactions
                  WHERE DAY = 28
                      AND atm_location = "Leggett Street"
                      AND transaction_type = "withdraw"));

-- Were they at the bakery ?

SELECT *
FROM bakery_security_logs
WHERE HOUR = 10
    AND MINUTE >= 15
    AND MINUTE <= 25
    AND activity = "exit"
    AND license_plate IN
        (SELECT license_plate
         FROM people
         WHERE id IN
                 (SELECT person_id
                  FROM bank_accounts
                  WHERE account_number IN
                          (SELECT account_number
                           FROM atm_transactions
                           WHERE DAY = 28
                               AND atm_location = "Leggett Street"
                               AND transaction_type = "withdraw")));

-- Were they at the flight ?

SELECT *
FROM passengers
WHERE passport_number IN
        (SELECT passport_number
         FROM people
         WHERE license_plate IN
                 (SELECT license_plate
                  FROM bakery_security_logs
                  WHERE HOUR = 10
                      AND MINUTE >= 15
                      AND MINUTE <= 25
                      AND activity = "exit"
                      AND license_plate IN
                          (SELECT license_plate
                           FROM people
                           WHERE id IN
                                   (SELECT person_id
                                    FROM bank_accounts
                                    WHERE account_number IN
                                            (SELECT account_number
                                             FROM atm_transactions
                                             WHERE DAY = 28
                                                 AND atm_location = "Leggett Street"
                                                 AND transaction_type = "withdraw")))));

-- Where those flights go?

SELECT *
FROM flights
WHERE id IN
        (SELECT flight_id
         FROM passengers
         WHERE passport_number IN
                 (SELECT passport_number
                  FROM people
                  WHERE license_plate IN
                          (SELECT license_plate
                           FROM bakery_security_logs
                           WHERE HOUR = 10
                               AND MINUTE >= 15
                               AND MINUTE <= 25
                               AND activity = "exit"
                               AND license_plate IN
                                   (SELECT license_plate
                                    FROM people
                                    WHERE id IN
                                            (SELECT person_id
                                             FROM bank_accounts
                                             WHERE account_number IN
                                                     (SELECT account_number
                                                      FROM atm_transactions
                                                      WHERE DAY = 28
                                                          AND atm_location = "Leggett Street"
                                                          AND transaction_type = "withdraw"))))));

-- OBSERVATION: As the thief made a call asking to his acomplish to buy an early flight...

SELECT *
FROM airports
WHERE id IN
        (SELECT destination_airport_id
         FROM flights
         WHERE DAY = 29
             AND id IN
                 (SELECT flight_id
                  FROM passengers
                  WHERE passport_number IN
                          (SELECT passport_number
                           FROM people
                           WHERE license_plate IN
                                   (SELECT license_plate
                                    FROM bakery_security_logs
                                    WHERE HOUR = 10
                                        AND MINUTE >= 15
                                        AND MINUTE <= 25
                                        AND activity = "exit"
                                        AND license_plate IN
                                            (SELECT license_plate
                                             FROM people
                                             WHERE id IN
                                                     (SELECT person_id
                                                      FROM bank_accounts
                                                      WHERE account_number IN
                                                              (SELECT account_number
                                                               FROM atm_transactions
                                                               WHERE DAY = 28
                                                                   AND atm_location = "Leggett Street"
                                                                   AND transaction_type = "withdraw"))))))
         ORDER BY HOUR
         LIMIT 1);

-- The city the thief ESCAPED TO:
 -- New York - LGA
 -- The THIEF is one of those caller:

SELECT *
FROM phone_calls
WHERE DAY = 28
    AND duration < 60
    AND caller IN
        (SELECT phone_number
         FROM people
         WHERE passport_number IN
                 (SELECT passport_number
                  FROM passengers
                  WHERE flight_id IN
                          (SELECT id
                           FROM flights
                           WHERE DAY = 29
                               AND destination_airport_id =
                                   (SELECT id
                                    FROM airports
                                    WHERE id IN
                                            (SELECT destination_airport_id
                                             FROM flights
                                             WHERE DAY = 29
                                                 AND id IN
                                                     (SELECT flight_id
                                                      FROM passengers
                                                      WHERE passport_number IN
                                                              (SELECT passport_number
                                                               FROM people
                                                               WHERE license_plate IN
                                                                       (SELECT license_plate
                                                                        FROM bakery_security_logs
                                                                        WHERE HOUR = 10
                                                                            AND MINUTE >= 15
                                                                            AND MINUTE <= 25
                                                                            AND activity = "exit"
                                                                            AND license_plate IN
                                                                                (SELECT license_plate
                                                                                 FROM people
                                                                                 WHERE id IN
                                                                                         (SELECT person_id
                                                                                          FROM bank_accounts
                                                                                          WHERE account_number IN
                                                                                                  (SELECT account_number
                                                                                                   FROM atm_transactions
                                                                                                   WHERE DAY = 28
                                                                                                       AND atm_location = "Leggett Street"
                                                                                                       AND transaction_type = "withdraw"))))))
                                             ORDER BY HOUR
                                             LIMIT 1))
                           ORDER BY HOUR
                           LIMIT 1)));

-- The ACCOMPLICE is one of those receiver

SELECT *
FROM people
WHERE phone_number IN
        (SELECT receiver
         FROM phone_calls
         WHERE DAY = 28
             AND duration < 60
             AND caller IN
                 (SELECT phone_number
                  FROM people
                  WHERE passport_number IN
                          (SELECT passport_number
                           FROM passengers
                           WHERE flight_id IN
                                   (SELECT id
                                    FROM flights
                                    WHERE DAY = 29
                                        AND destination_airport_id =
                                            (SELECT id
                                             FROM airports
                                             WHERE id IN
                                                     (SELECT destination_airport_id
                                                      FROM flights
                                                      WHERE DAY = 29
                                                          AND id IN
                                                              (SELECT flight_id
                                                               FROM passengers
                                                               WHERE passport_number IN
                                                                       (SELECT passport_number
                                                                        FROM people
                                                                        WHERE license_plate IN
                                                                                (SELECT license_plate
                                                                                 FROM bakery_security_logs
                                                                                 WHERE HOUR = 10
                                                                                     AND MINUTE >= 15
                                                                                     AND MINUTE <= 25
                                                                                     AND activity = "exit"
                                                                                     AND license_plate IN
                                                                                         (SELECT license_plate
                                                                                          FROM people
                                                                                          WHERE id IN
                                                                                                  (SELECT person_id
                                                                                                   FROM bank_accounts
                                                                                                   WHERE account_number IN
                                                                                                           (SELECT account_number
                                                                                                            FROM atm_transactions
                                                                                                            WHERE DAY = 28
                                                                                                                AND atm_location = "Leggett Street"
                                                                                                                AND transaction_type = "withdraw"))))))
                                                      ORDER BY HOUR
                                                      LIMIT 1))
                                    ORDER BY HOUR
                                    LIMIT 1))));

-- Those receiver which own a bank account ?

SELECT *
FROM bank_accounts
WHERE person_id IN
        (SELECT id
         FROM people
         WHERE phone_number IN
                 (SELECT receiver
                  FROM phone_calls
                  WHERE DAY = 28
                      AND duration < 60
                      AND caller IN
                          (SELECT phone_number
                           FROM people
                           WHERE passport_number IN
                                   (SELECT passport_number
                                    FROM passengers
                                    WHERE flight_id IN
                                            (SELECT id
                                             FROM flights
                                             WHERE DAY = 29
                                                 AND destination_airport_id =
                                                     (SELECT id
                                                      FROM airports
                                                      WHERE id IN
                                                              (SELECT destination_airport_id
                                                               FROM flights
                                                               WHERE DAY = 29
                                                                   AND id IN
                                                                       (SELECT flight_id
                                                                        FROM passengers
                                                                        WHERE passport_number IN
                                                                                (SELECT passport_number
                                                                                 FROM people
                                                                                 WHERE license_plate IN
                                                                                         (SELECT license_plate
                                                                                          FROM bakery_security_logs
                                                                                          WHERE HOUR = 10
                                                                                              AND MINUTE >= 15
                                                                                              AND MINUTE <= 25
                                                                                              AND activity = "exit"
                                                                                              AND license_plate IN
                                                                                                  (SELECT license_plate
                                                                                                   FROM people
                                                                                                   WHERE id IN
                                                                                                           (SELECT person_id
                                                                                                            FROM bank_accounts
                                                                                                            WHERE account_number IN
                                                                                                                    (SELECT account_number
                                                                                                                     FROM atm_transactions
                                                                                                                     WHERE DAY = 28
                                                                                                                         AND atm_location = "Leggett Street"
                                                                                                                         AND transaction_type = "withdraw"))))))
                                                               ORDER BY HOUR
                                                               LIMIT 1))
                                             ORDER BY HOUR
                                             LIMIT 1)))));

-- Those bank account which were managed at the July 28th ?

SELECT *
FROM atm_transactions
WHERE DAY = 28
    AND transaction_type = "withdraw"
    AND account_number IN
        (SELECT account_number
         FROM bank_accounts
         WHERE person_id IN
                 (SELECT id
                  FROM people
                  WHERE phone_number IN
                          (SELECT receiver
                           FROM phone_calls
                           WHERE DAY = 28
                               AND duration < 60
                               AND caller IN
                                   (SELECT phone_number
                                    FROM people
                                    WHERE passport_number IN
                                            (SELECT passport_number
                                             FROM passengers
                                             WHERE flight_id IN
                                                     (SELECT id
                                                      FROM flights
                                                      WHERE DAY = 29
                                                          AND destination_airport_id =
                                                              (SELECT id
                                                               FROM airports
                                                               WHERE id IN
                                                                       (SELECT destination_airport_id
                                                                        FROM flights
                                                                        WHERE DAY = 29
                                                                            AND id IN
                                                                                (SELECT flight_id
                                                                                 FROM passengers
                                                                                 WHERE passport_number IN
                                                                                         (SELECT passport_number
                                                                                          FROM people
                                                                                          WHERE license_plate IN
                                                                                                  (SELECT license_plate
                                                                                                   FROM bakery_security_logs
                                                                                                   WHERE HOUR = 10
                                                                                                       AND MINUTE >= 15
                                                                                                       AND MINUTE <= 25
                                                                                                       AND activity = "exit"
                                                                                                       AND license_plate IN
                                                                                                           (SELECT license_plate
                                                                                                            FROM people
                                                                                                            WHERE id IN
                                                                                                                    (SELECT person_id
                                                                                                                     FROM bank_accounts
                                                                                                                     WHERE account_number IN
                                                                                                                             (SELECT account_number
                                                                                                                              FROM atm_transactions
                                                                                                                              WHERE DAY = 28
                                                                                                                                  AND atm_location = "Leggett Street"
                                                                                                                                  AND transaction_type = "withdraw"))))))
                                                                        ORDER BY HOUR
                                                                        LIMIT 1))
                                                      ORDER BY HOUR
                                                      LIMIT 1))))));

-- ACCOMPLICE's id

SELECT *
FROM bank_accounts
WHERE account_number IN
        (SELECT account_number
         FROM atm_transactions
         WHERE DAY = 28
             AND transaction_type = "withdraw"
             AND account_number IN
                 (SELECT account_number
                  FROM bank_accounts
                  WHERE person_id IN
                          (SELECT id
                           FROM people
                           WHERE phone_number IN
                                   (SELECT receiver
                                    FROM phone_calls
                                    WHERE DAY = 28
                                        AND duration < 60
                                        AND caller IN
                                            (SELECT phone_number
                                             FROM people
                                             WHERE passport_number IN
                                                     (SELECT passport_number
                                                      FROM passengers
                                                      WHERE flight_id IN
                                                              (SELECT id
                                                               FROM flights
                                                               WHERE DAY = 29
                                                                   AND destination_airport_id =
                                                                       (SELECT id
                                                                        FROM airports
                                                                        WHERE id IN
                                                                                (SELECT destination_airport_id
                                                                                 FROM flights
                                                                                 WHERE DAY = 29
                                                                                     AND id IN
                                                                                         (SELECT flight_id
                                                                                          FROM passengers
                                                                                          WHERE passport_number IN
                                                                                                  (SELECT passport_number
                                                                                                   FROM people
                                                                                                   WHERE license_plate IN
                                                                                                           (SELECT license_plate
                                                                                                            FROM bakery_security_logs
                                                                                                            WHERE HOUR = 10
                                                                                                                AND MINUTE >= 15
                                                                                                                AND MINUTE <= 25
                                                                                                                AND activity = "exit"
                                                                                                                AND license_plate IN
                                                                                                                    (SELECT license_plate
                                                                                                                     FROM people
                                                                                                                     WHERE id IN
                                                                                                                             (SELECT person_id
                                                                                                                              FROM bank_accounts
                                                                                                                              WHERE account_number IN
                                                                                                                                      (SELECT account_number
                                                                                                                                       FROM atm_transactions
                                                                                                                                       WHERE DAY = 28
                                                                                                                                           AND atm_location = "Leggett Street"
                                                                                                                                           AND transaction_type = "withdraw"))))))
                                                                                 ORDER BY HOUR
                                                                                 LIMIT 1))
                                                               ORDER BY HOUR
                                                               LIMIT 1)))))));

-- The ACCOMPLICE is:

SELECT *
FROM people
WHERE id IN
        (SELECT person_id
         FROM bank_accounts
         WHERE account_number IN
                 (SELECT account_number
                  FROM atm_transactions
                  WHERE DAY = 28
                      AND transaction_type = "withdraw"
                      AND account_number IN
                          (SELECT account_number
                           FROM bank_accounts
                           WHERE person_id IN
                                   (SELECT id
                                    FROM people
                                    WHERE phone_number IN
                                            (SELECT receiver
                                             FROM phone_calls
                                             WHERE DAY = 28
                                                 AND duration < 60
                                                 AND caller IN
                                                     (SELECT phone_number
                                                      FROM people
                                                      WHERE passport_number IN
                                                              (SELECT passport_number
                                                               FROM passengers
                                                               WHERE flight_id IN
                                                                       (SELECT id
                                                                        FROM flights
                                                                        WHERE DAY = 29
                                                                            AND destination_airport_id =
                                                                                (SELECT id
                                                                                 FROM airports
                                                                                 WHERE id IN
                                                                                         (SELECT destination_airport_id
                                                                                          FROM flights
                                                                                          WHERE DAY = 29
                                                                                              AND id IN
                                                                                                  (SELECT flight_id
                                                                                                   FROM passengers
                                                                                                   WHERE passport_number IN
                                                                                                           (SELECT passport_number
                                                                                                            FROM people
                                                                                                            WHERE license_plate IN
                                                                                                                    (SELECT license_plate
                                                                                                                     FROM bakery_security_logs
                                                                                                                     WHERE HOUR = 10
                                                                                                                         AND MINUTE >= 15
                                                                                                                         AND MINUTE <= 25
                                                                                                                         AND activity = "exit"
                                                                                                                         AND license_plate IN
                                                                                                                             (SELECT license_plate
                                                                                                                              FROM people
                                                                                                                              WHERE id IN
                                                                                                                                      (SELECT person_id
                                                                                                                                       FROM bank_accounts
                                                                                                                                       WHERE account_number IN
                                                                                                                                               (SELECT account_number
                                                                                                                                                FROM atm_transactions
                                                                                                                                                WHERE DAY = 28
                                                                                                                                                    AND atm_location = "Leggett Street"
                                                                                                                                                    AND transaction_type = "withdraw"))))))
                                                                                          ORDER BY HOUR
                                                                                          LIMIT 1))
                                                                        ORDER BY HOUR
                                                                        LIMIT 1))))))));

-- Jack
 -- But from what number he's received a call?

SELECT *
FROM phone_calls
WHERE DAY = 28
    AND duration < 60
    AND receiver IN
        (SELECT phone_number
         FROM people
         WHERE id IN
                 (SELECT person_id
                  FROM bank_accounts
                  WHERE account_number IN
                          (SELECT account_number
                           FROM atm_transactions
                           WHERE DAY = 28
                               AND transaction_type = "withdraw"
                               AND account_number IN
                                   (SELECT account_number
                                    FROM bank_accounts
                                    WHERE person_id IN
                                            (SELECT id
                                             FROM people
                                             WHERE phone_number IN
                                                     (SELECT receiver
                                                      FROM phone_calls
                                                      WHERE DAY = 28
                                                          AND duration < 60
                                                          AND caller IN
                                                              (SELECT phone_number
                                                               FROM people
                                                               WHERE passport_number IN
                                                                       (SELECT passport_number
                                                                        FROM passengers
                                                                        WHERE flight_id IN
                                                                                (SELECT id
                                                                                 FROM flights
                                                                                 WHERE DAY = 29
                                                                                     AND destination_airport_id =
                                                                                         (SELECT id
                                                                                          FROM airports
                                                                                          WHERE id IN
                                                                                                  (SELECT destination_airport_id
                                                                                                   FROM flights
                                                                                                   WHERE DAY = 29
                                                                                                       AND id IN
                                                                                                           (SELECT flight_id
                                                                                                            FROM passengers
                                                                                                            WHERE passport_number IN
                                                                                                                    (SELECT passport_number
                                                                                                                     FROM people
                                                                                                                     WHERE license_plate IN
                                                                                                                             (SELECT license_plate
                                                                                                                              FROM bakery_security_logs
                                                                                                                              WHERE HOUR = 10
                                                                                                                                  AND MINUTE >= 15
                                                                                                                                  AND MINUTE <= 25
                                                                                                                                  AND activity = "exit"
                                                                                                                                  AND license_plate IN
                                                                                                                                      (SELECT license_plate
                                                                                                                                       FROM people
                                                                                                                                       WHERE id IN
                                                                                                                                               (SELECT person_id
                                                                                                                                                FROM bank_accounts
                                                                                                                                                WHERE account_number IN
                                                                                                                                                        (SELECT account_number
                                                                                                                                                         FROM atm_transactions
                                                                                                                                                         WHERE DAY = 28
                                                                                                                                                             AND atm_location = "Leggett Street"
                                                                                                                                                             AND transaction_type = "withdraw"))))))
                                                                                                   ORDER BY HOUR
                                                                                                   LIMIT 1))
                                                                                 ORDER BY HOUR
                                                                                 LIMIT 1)))))))));

-- Whos the number above is ?
-- The THIEF is

SELECT *
FROM people
WHERE phone_number IN
        (SELECT caller
         FROM phone_calls
         WHERE DAY = 28
             AND duration < 60
             AND receiver IN
                 (SELECT phone_number
                  FROM people
                  WHERE id IN
                          (SELECT person_id
                           FROM bank_accounts
                           WHERE account_number IN
                                   (SELECT account_number
                                    FROM atm_transactions
                                    WHERE DAY = 28
                                        AND transaction_type = "withdraw"
                                        AND account_number IN
                                            (SELECT account_number
                                             FROM bank_accounts
                                             WHERE person_id IN
                                                     (SELECT id
                                                      FROM people
                                                      WHERE phone_number IN
                                                              (SELECT receiver
                                                               FROM phone_calls
                                                               WHERE DAY = 28
                                                                   AND duration < 60
                                                                   AND caller IN
                                                                       (SELECT phone_number
                                                                        FROM people
                                                                        WHERE passport_number IN
                                                                                (SELECT passport_number
                                                                                 FROM passengers
                                                                                 WHERE flight_id IN
                                                                                         (SELECT id
                                                                                          FROM flights
                                                                                          WHERE DAY = 29
                                                                                              AND destination_airport_id =
                                                                                                  (SELECT id
                                                                                                   FROM airports
                                                                                                   WHERE id IN
                                                                                                           (SELECT destination_airport_id
                                                                                                            FROM flights
                                                                                                            WHERE DAY = 29
                                                                                                                AND id IN
                                                                                                                    (SELECT flight_id
                                                                                                                     FROM passengers
                                                                                                                     WHERE passport_number IN
                                                                                                                             (SELECT passport_number
                                                                                                                              FROM people
                                                                                                                              WHERE license_plate IN
                                                                                                                                      (SELECT license_plate
                                                                                                                                       FROM bakery_security_logs
                                                                                                                                       WHERE HOUR = 10
                                                                                                                                           AND MINUTE >= 15
                                                                                                                                           AND MINUTE <= 25
                                                                                                                                           AND activity = "exit"
                                                                                                                                           AND license_plate IN
                                                                                                                                               (SELECT license_plate
                                                                                                                                                FROM people
                                                                                                                                                WHERE id IN
                                                                                                                                                        (SELECT person_id
                                                                                                                                                         FROM bank_accounts
                                                                                                                                                         WHERE account_number IN
                                                                                                                                                                 (SELECT account_number
                                                                                                                                                                  FROM atm_transactions
                                                                                                                                                                  WHERE DAY = 28
                                                                                                                                                                      AND atm_location = "Leggett Street"
                                                                                                                                                                      AND transaction_type = "withdraw"))))))
                                                                                                            ORDER BY HOUR
                                                                                                            LIMIT 1))
                                                                                          ORDER BY HOUR
                                                                                          LIMIT 1))))))))));

-- Sofia
 -- Mistery not solve (?)
-- Maybe I lost the trail or there are few steps to reach
-- Taking a second look ...

SELECT *
FROM flights
WHERE DAY = 29
ORDER BY HOUR
LIMIT 1; -- Earliest flight of the day


SELECT *
FROM passengers
WHERE flight_id = 36; -- 8 passports
 -- Which of those passports have take another flight ?


SELECT *
FROM flights
WHERE origin_airport_id = 4
    AND id >= 36
    AND DAY >= 29
ORDER BY DAY,
         HOUR,
         MINUTE;

-- Flight 47 and 42 returned to City
 -- Maybe the thief take the 2nd flight id 43 which has destination (1) without return

SELECT *
FROM passengers
WHERE flight_id = 43;


SELECT *
FROM people
WHERE passport_number IN
        (SELECT passport_number
         FROM passengers
         WHERE flight_id = 43);


SELECT *
FROM people
WHERE name LIKE "So%ia";

-- Cold:

SELECT *
FROM bakery_security_logs
WHERE DAY = 28
    AND HOUR = 10
    AND MINUTE <=25
    AND license_plate IN
        (SELECT license_plate
         FROM people
         WHERE passport_number IN
                 (SELECT passport_number
                  FROM passengers
                  WHERE flight_id = 43));

-- Trying to make the right query, I mean the right 4 queries based in 3 interviews that mentions bakery
 -- 1st:
 --

SELECT *
FROM bakery_security_logs
WHERE DAY = 28
    AND HOUR = 10
    AND MINUTE <=25
    AND activity = "exit";

-- 2nd:
 --

SELECT *
FROM atm_transactions
WHERE DAY = 28
    AND atm_location = "Leggett Street"
    AND transaction_type = "withdraw";

-- 3rd:
 --

SELECT *
FROM phone_calls
WHERE DAY = 28
    AND duration <= 60;

-- 4rd:
 --

SELECT *
FROM flights
WHERE DAY = 29
    AND HOUR < 12;

--------------------------------------------------------------------------------------------------
-- Nestingg queries to get the names of the suspects
 -- 1st:
 --

SELECT *
FROM people
WHERE license_plate IN
        (SELECT license_plate
         FROM bakery_security_logs
         WHERE DAY = 28
             AND HOUR = 10
             AND MINUTE <=25
             AND activity = "exit");

-- 2nd:
 --

SELECT *
FROM people
WHERE id IN
        (SELECT person_id
         FROM bank_accounts
         WHERE account_number IN
                 (SELECT account_number
                  FROM atm_transactions
                  WHERE DAY = 28
                      AND atm_location = "Leggett Street"
                      AND transaction_type = "withdraw"));

-- 3rd:
 --

SELECT *
FROM people
WHERE phone_number IN
        (SELECT caller
         FROM phone_calls
         WHERE DAY = 28
             AND duration <= 60);

-- 4rd:
 --

SELECT *
FROM people
WHERE passport_number IN
        (SELECT passport_number
         FROM passengers
         WHERE flight_id IN
                 (SELECT id
                  FROM flights
                  WHERE DAY = 29
                      AND HOUR < 12));

-- After looking the names from those four queries... I began to think about querying
-- Who appears in all four queries...
--

SELECT name,
       COUNT(name) AS counts
FROM
    (SELECT name
     FROM people
     WHERE license_plate IN
             (SELECT license_plate
              FROM bakery_security_logs
              WHERE DAY = 28
                  AND HOUR = 10
                  AND MINUTE <=25
                  AND activity = "exit")
     UNION ALL SELECT name
     FROM people
     WHERE id IN
             (SELECT person_id
              FROM bank_accounts
              WHERE account_number IN
                      (SELECT account_number
                       FROM atm_transactions
                       WHERE DAY = 28
                           AND atm_location = "Leggett Street"
                           AND transaction_type = "withdraw"))
     UNION ALL SELECT name
     FROM people
     WHERE phone_number IN
             (SELECT caller
              FROM phone_calls
              WHERE DAY = 28
                  AND duration <= 60)
     UNION ALL SELECT name
     FROM people
     WHERE passport_number IN
             (SELECT passport_number
              FROM passengers
              WHERE flight_id IN
                      (SELECT id
                       FROM flights
                       WHERE DAY = 29
                           AND HOUR < 12))) AS combined_queries
GROUP BY name
ORDER BY counts DESC
LIMIT 1;

-- The THIEF is BRUCE
 -- Where does Him go ?

SELECT city
FROM airports
WHERE id IN
        (SELECT destination_airport_id
         FROM flights
         WHERE id IN
                 (SELECT flight_id
                  FROM passengers
                  WHERE passport_number IN
                          (SELECT passport_number
                           FROM people
                           WHERE name = "Bruce")));

-- The city the thief ESCAPED TO: New York City
 -- Who the thiefs called from the bakery ?

SELECT name
FROM people
WHERE phone_number IN
        (SELECT receiver
         FROM phone_calls
         WHERE DAY = 28
             AND duration <= 60
             AND caller IN
                 (SELECT phone_number
                  FROM people
                  WHERE name = "Bruce"));

-- Bruce called Robin
 -- Does Robin received another call same day?

SELECT name
FROM people
WHERE phone_number IN
        (SELECT caller
         FROM phone_calls
         WHERE DAY = 28
             AND receiver IN
                 (SELECT phone_number
                  FROM people
                  WHERE name = "Robin"));

-- None but Bruce
