def immutability_of_string():
    user_name_id_before, user_name_id_after = collect_user_info()
    if user_name_id_before != user_name_id_after:
        print("since separate string obj created and stored at new memory location, strings are immutable")
        assert True
    else:
        print("since same string being modified and stored at same memory location, strings are mutable")
        assert False


def collect_user_info():
    user_name = input("Please Enter Your First Name\n")
    user_name_id_before = id(user_name)
    print(f"string '{user_name}' stored at memory location - {user_name_id_before}")
    user_name = user_name + " " + input("Please Enter Your Last Name\n")
    user_name_id_after = id(user_name)
    print(f"string '{user_name}' stored at memory location - {user_name_id_after}")
    return user_name_id_before, user_name_id_after


immutability_of_string()