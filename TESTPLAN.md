# Test Plan

| No. | Input | Expected result | Actual result | Pass/Fail |

| 1 | Chose 3, enter a made-up ID and name, then enter `abc` for component count, Show an error message and return to the menu without crashing, showed error message without crashing, Passed.

| 2 | Choose 3, enter a made-up ID and name, then enter `1` for component count, The kit is added successfully, shows arduino kit added, passed.

| 3 | Choose 1 to view equipment, Each item shows its ID, description, and status, same as expected result, passed.

| 4 | Choose 2, enter a valid laptop ID, name, and operating system, Laptop is added, shows laptop added, passed.

| 5 | Choose 4, search for `L001`, Matching item is shown, matching laptop shown, passed.

| 6 | Choose 4, search for `X999`, “No equipment found” message appears, error message appeared, passed.

| 7 | Choose 5, lend `L001`, then view it, It shows “On loan.” , shows item on loan, passed.

| 8 | Choose 5, try lending `L001` again, Already-on-loan message appears, shows item already on loan, passed.

| 9 | Choose 6, return `L001`, then view it, It shows “Available.” , shows item is available, passed.

| 10 | Add a new item, exit, restart, and view equipment, The new item is still saved, new item still saved, passed.