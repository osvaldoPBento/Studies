import csv
from sys import argv
from sys import exit
import csv


def main():

    # TO DO: Check for command-line usage
    if len(argv) != 3:
        print()
        print("Incorret number of arguments! - Corret usage: dna.py file1 file2")
        print()
        exit(1)  # return
    else:
        database = argv[1]  # CSV
        seqFile = argv[2]  # TXT


# TO DO: Read database file into a variable
    db_rows = []
    with open(database) as file:
        reader = csv.DictReader(file)
        for row in reader:
            db_rows.append(row)
    file.closed

# TO DO: Read DNA sequence file into a variable
    with open(seqFile, encoding="utf-8") as txt:
        sequence = txt.read()
    txt.closed


# TO DO: Find longest match of each STR in DNA sequence
# Cretes a dictionary with the counts of each STR sequences
    db_head = []
    seq_score_key = []
    db_head = list(db_rows[0].keys())
    sequ_match = 0
    for i in db_head:
        sequ_match += 1
        str_name = i
        seq_score_key.append(str_name)
        # print(str_name)
    seq_score_key.pop(0)
    sequ_match -= 1

    seq_score_val = []
    for i in seq_score_key:
        count = longest_match(sequence, i)
        seq_score_val.append(count)

    seq_score_dic = dict(zip(seq_score_key, seq_score_val))


# TO DO: Check database for matching profiles
# Creates a scoreboard of str matches of each subject
    match_sb = {}
    for i in db_rows:
        line = i
        x = 0
        for k, v in line.items():
            if x == 0:
                name = v
                match_sb[name] = []
                x += 1
            else:
                dnastr = k
                strcount = int(v)
                # lngst_rn = longest_match(sequence, dnastr)
                seq_val = int(seq_score_dic.get(dnastr))
                if strcount == seq_val:
                    match_sb[name].append(1)
                else:
                    match_sb[name].append(0)


# Calculates total matches per subject
    final_score = {}
    matches = []
    for k, v in match_sb.items():
        matches = v
        m = 0
        for i in matches:
            i = int(i)
            m = m + i
        final_score[k] = m


# Classifies final_score in descending order
    classification = {}
    classification = dict(sorted(final_score.items(), key=lambda item: item[1], reverse=True))

    subj_match = ''
    subj_match = next((key for key, val in classification.items() if val == sequ_match), None)

    if subj_match != None:
        print(subj_match)
    else:
        print("No match")

    return


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match in the substring
            else:
                break

        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in sequence, return longest run found
    return longest_run


main()
