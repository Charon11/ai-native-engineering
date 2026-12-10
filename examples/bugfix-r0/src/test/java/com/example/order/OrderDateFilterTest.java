package com.example.order;

// Illustrative excerpt: regression tests written before the fix.

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

class OrderDateFilterTest {

    @Test
    @DisplayName("AC-001: an order placed on the end date is included")
    void endDateIsInclusive() { /* ... */ }

    @Test
    @DisplayName("AC-002: an order placed the day after the end date is excluded")
    void dayAfterEndDateIsExcluded() { /* ... */ }
}
