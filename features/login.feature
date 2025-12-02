Feature: User Login

  Scenario Outline: Valid Login
    Given the user navigates to the login page
    When the user enters email "<email>" and password "<password>"
    Then the user should view Successful Login message

  Examples:
    | email               | password     |
    | tom@smith.com | tomPassword |
    | john@doe.com           | johnPassword |
    | qa_testers@qabrains.com  | Password123 |