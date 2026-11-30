-- Fill <table>, <end_date_field>, <owner_field> and the email from references/accounts.md.
-- Status and deleted-flag column names are not recorded yet: inspect the table once
-- (select * ... limit 1), then add "open, not deleted" filters and save them here.
select *
from <table>
where <owner_field> = '<my email>'
order by <end_date_field>;
