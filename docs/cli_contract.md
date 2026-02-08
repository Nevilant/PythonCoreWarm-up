| Area  | Command | Args                    | Error kind | Exit code | Message contains     |
|-------|---------|-------------------------|------------|-----------|----------------------|
| calc  | add     | calc add --a 1 --b 2    | SUCCESS    | 0         | 3.0                  |
| calc  | add     | calc add --a 1          | ARITY      | 2         | Not enough arguments |
| calc  | add     | calc add --a --b 2      | ARITY      | 2         | Not enough arguments |
| calc  | add     | calc add 1 2            | ARITY      | 2         | Not enough arguments |
| calc  | add     | calc add --a 1 --b 2 3  | ARITY      | 2         | Too many arguments   |
| calc  | add     | calc add --x 1 --b 2    | FORMAT     | 2         | Bad format           |
| calc  | div     | calc div --a 1 --b 0    | DOMAIN     | 1         | division by zero     |
| calc  | add     | wut add --a 1 --b 2     | UNKNOWN    | 2         | Unknown group: wut   |
| calc  | add     | calc wut --a 1 --b 2    | UNKNOWN    | 2         | Unknown command: wut |
| stats | mean    | stats mean --nums 1 2 3 | SUCCESS    | 0         | 2.0                  |
| stats | mean    | stats mean 1 2 3        | FORMAT     | 2         | Bad format           |
| stats | mean    | stats mean --nums       | ARITY      | 2         | Not enough arguments |
