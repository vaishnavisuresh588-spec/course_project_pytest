from student import process_student_data

def test_default_values():
    result = process_student_data(["student.py"])

    assert result["name"] == "Vaishnavi Suresh"
    assert result["department"] == "BCA"
    assert result["semester"] == "3"
    assert result["total"] == 270
    assert result["grade"] == "A"

def test_command_line_arguments():
    args = [
        "student.py",
        "Puvi",
        "BCA",
        "3",
        "85",
        "99",
        "98"
    ]

    result = process_student_data(args)

    assert result["name"] == "Puvi"
    assert result["total"] == 282
    assert result["average"] == 94
    assert result["grade"] == "A"