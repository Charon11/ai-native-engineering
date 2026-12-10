package com.example.customer;

// Illustrative excerpt: each test names the acceptance criterion it verifies,
// so that automated checks can trace AC-xxx identifiers to tests.

import io.quarkus.test.junit.QuarkusTest;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import static io.restassured.RestAssured.given;
import static org.hamcrest.Matchers.*;

@QuarkusTest
class CustomerSearchResourceTest {

    @Test
    @DisplayName("AC-001: partial, case-insensitive email search returns the customer")
    void searchByPartialEmail() {
        given().queryParam("email", "alice@example")
            .when().get("/api/customers")
            .then().statusCode(200).body("items.email", hasItem("Alice@Example.com"));
    }

    @Test
    @DisplayName("AC-002: no match returns an empty page with status 200")
    void noMatch() {
        given().queryParam("email", "nobody@")
            .when().get("/api/customers")
            .then().statusCode(200).body("items", empty());
    }

    @Test
    @DisplayName("AC-003: results are paginated by 20 with the total count")
    void pagination() {
        given().queryParam("email", "bulk-").queryParam("page", 0)
            .when().get("/api/customers")
            .then().statusCode(200).body("items.size()", is(20)).body("total", is(45));
    }

    @Test
    @DisplayName("AC-004: a term shorter than 3 characters is rejected")
    void termTooShort() {
        given().queryParam("email", "al")
            .when().get("/api/customers")
            .then().statusCode(400).body("code", is("SEARCH_TERM_TOO_SHORT"));
    }
}
