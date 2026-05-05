import csv
import sys


def main():

    # TODO: Check for command-line usage

    if not len(sys.argv) == 3:
        print("Use the following command: python3 [file] [database].csv [sequence].txt")
        return

    # TODO: Read database file into a variable

    people_list = []

    with open(sys.argv[1], newline="") as csvfile:
        database = csv.reader(csvfile)
        # Get first row with next() and rm first element ("name") with pop()
        STRs_types = next(database)
        STRs_types.pop(0)

        for row in database:
            people_list.append(row)

    # TODO: Read DNA sequence file into a variable

    with open(sys.argv[2]) as textfile:
        sequence_text = textfile.read()

    # TODO: Find longest match of each STR in DNA sequence

    # Create dna object and add longest match for each STR
    dna = {}
    for STR in STRs_types:
        dna[STR] = longest_match(sequence_text, STR)


    # TODO: Check database for matching profiles
    total_STRs_count = len(people_list[0]) - 1 

    for person in people_list:
        match_count = 0
        index = 1
        for STR in STRs_types:
            if dna[STR] == int(person[index]):
                match_count = match_count + 1
            index = index + 1
        if match_count == total_STRs_count:
            matching_individual = person[0]
            print (matching_individual)
            return
    
    print ("No match")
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
