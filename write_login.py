content = open('src/main/resources/templates/login.html', 'w', encoding='utf-8')
content.write("""<!DOCTYPE html>
<html lang="en" xmlns:th="http://www.thymeleaf.org">
<div th:insert="~{fragments/base :: assetsHead}"></div>
<body>
<nav th:replace="~{fragments/navbar :: navbar}"></nav>
<div class="app-container">
    <div class="app-header">
        <h2 class="mb-4">Login</h2>
    </div>
    <div class="players-card">
        <form th:action="@{/login}" method="post">
            <div class="mb-3">
                <label for="username" class="form-label">Username</label>
                <input type="text" class="form-control" id="username" name="username" required>
            </div>
            <div class="mb-3">
                <label for="password" class="form-label">Password</label>
                <input type="password" class="form-control" id="password" name="password" required>
            </div>
            <button type="submit" class="btn btn-primary btn-lg">Login</button>
            <a th:href="@{/register}" class="btn btn-secondary btn-lg ms-2">Register</a>
        </form>
    </div>
</div>
<div th:insert="~{fragments/base :: assetsScripts}"></div>
</body>
</html>""")
content.close()
print('done')
