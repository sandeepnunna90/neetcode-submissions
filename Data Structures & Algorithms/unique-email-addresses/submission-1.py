class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        res = set()

        for email in emails: 

            em = email.split("@")
            localName, domainName = em[0], em[1]

            local = localName.split("+")[0].replace(".", "")
            newEmail = local + "@" + domainName

            res.add(newEmail)

        return len(res)