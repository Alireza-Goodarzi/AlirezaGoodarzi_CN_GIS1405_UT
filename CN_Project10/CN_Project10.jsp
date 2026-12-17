<%@ page contentType="text/plain; charset=UTF-8" pageEncoding="UTF-8" %>
<%@ page import="java.lang.Math" %>
<%
    // Read query parameters: x1, y1, x2, y2
    String sx1 = request.getParameter("x1");
    String sy1 = request.getParameter("y1");
    String sx2 = request.getParameter("x2");
    String sy2 = request.getParameter("y2");

    // Validate that all four are present
    if (sx1 == null || sy1 == null || sx2 == null || sy2 == null) {
        response.setStatus(400);
        out.print("ERROR: missing parameters. Provide x1, y1, x2, y2.");
        return;
    }

    try {
        double x1 = Double.parseDouble(sx1);
        double y1 = Double.parseDouble(sy1);
        double x2 = Double.parseDouble(sx2);
        double y2 = Double.parseDouble(sy2);

        double distance = Math.sqrt(Math.pow(x2 - x1, 2) + Math.pow(y2 - y1, 2));

        // Output plain text result
        out.print(distance);

    } catch (NumberFormatException e) {
        response.setStatus(400);
        out.print("ERROR: coordinates must be numeric.");
    }
%>